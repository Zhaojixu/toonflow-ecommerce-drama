"""Assemble verified 9:16 Toonflow MiniMax-H3 clips into a clean zero-subtitle master MP4."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys


def resolve_binary(explicit: str | None, env_var: str, name: str) -> str:
    """Resolve executable path from CLI flag, environment variable, or system PATH."""
    if explicit and os.path.exists(explicit):
        return explicit
    env_val = os.environ.get(env_var)
    if env_val and os.path.exists(env_val):
        return env_val
    found = shutil.which(name)
    if found:
        return found
    raise FileNotFoundError(
        f"Could not locate {name}. Install FFmpeg on PATH, set {env_var}, or pass --{name}."
    )


def run(cmd: list[str]) -> str:
    """Execute subprocess and return combined stdout/stderr, raising on failure."""
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed ({proc.returncode}): {' '.join(cmd)}\n{proc.stderr}")
    return proc.stdout + "\n" + proc.stderr


def probe_duration(ffprobe: str, path: str) -> float:
    """Return exact clip duration in seconds via ffprobe."""
    out = run([
        ffprobe, "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        path,
    ])
    return float(out.strip().splitlines()[0])


def assemble(
    project_dir: str,
    clips: list[str],
    output_path: str,
    ffmpeg: str,
    ffprobe: str,
    width: int = 1080,
    height: int = 1920,
    fps: int = 30,
    video_bitrate: str = "6200k",
    maxrate: str = "6800k",
    bufsize: str = "12400k",
    target_lufs: float = -14.0,
    seam_fade_sec: float = 0.015,
    work_dir: str | None = None,
) -> str:
    """Normalize, concatenate, 2-pass loudnorm, and export a clean subtitle-free MP4."""
    if not clips:
        raise ValueError("At least one clip is required.")

    work = work_dir or os.path.join(project_dir, "_build_tmp")
    os.makedirs(work, exist_ok=True)
    norm_paths: list[str] = []

    vf_norm = f"scale={width}:{height}:flags=lanczos,setsar=1,fps={fps},format=yuv420p"

    for idx, clip in enumerate(clips, start=1):
        src = clip if os.path.isabs(clip) else os.path.join(project_dir, clip)
        if not os.path.exists(src):
            raise FileNotFoundError(f"Missing input clip #{idx}: {src}")
        dur = probe_duration(ffprobe, src)
        fade_out_st = max(0.05, dur - seam_fade_sec)
        af_norm = (
            "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"afade=t=in:d={seam_fade_sec:.3f},afade=t=out:st={fade_out_st:.3f}:d={seam_fade_sec:.3f}"
        )
        dst = os.path.join(work, f"norm_{idx:02d}.mp4")
        run([
            ffmpeg, "-y", "-i", src,
            "-vf", vf_norm,
            "-af", af_norm,
            "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
            dst,
        ])
        norm_paths.append(dst)

    list_file = os.path.join(work, "concat.txt")
    with open(list_file, "w", encoding="utf-8") as f:
        for p in norm_paths:
            f.write(f"file '{p.replace(chr(92), '/')}'\n")

    concat_mp4 = os.path.join(work, "concat_raw.mp4")
    run([ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", list_file, "-c", "copy", concat_mp4])

    null_sink = "NUL" if os.name == "nt" else "/dev/null"
    pass1 = run([
        ffmpeg, "-y", "-i", concat_mp4,
        "-af", f"loudnorm=I={target_lufs}:TP=-1.5:LRA=11:print_format=json",
        "-f", "null", null_sink,
    ])
    match = re.search(r"\{[\s\S]*?\"input_i\"[\s\S]*?\}", pass1)
    if not match:
        raise RuntimeError(f"Failed to parse loudnorm pass1 metrics:\n{pass1}")
    stats = json.loads(match.group(0))

    loudnorm_filter = (
        f"loudnorm=I={target_lufs}:TP=-1.5:LRA=11:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true"
    )

    final_out = output_path if os.path.isabs(output_path) else os.path.join(project_dir, output_path)
    os.makedirs(os.path.dirname(final_out), exist_ok=True)
    run([
        ffmpeg, "-y", "-i", concat_mp4,
        "-c:v", "libx264", "-preset", "medium",
        "-b:v", video_bitrate, "-maxrate", maxrate, "-bufsize", bufsize,
        "-pix_fmt", "yuv420p",
        "-af", loudnorm_filter,
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart",
        final_out,
    ])
    return final_out


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble clean zero-subtitle 9:16 master MP4.")
    parser.add_argument("--project-dir", required=True, help="Root Toonflow project directory.")
    parser.add_argument("--output", required=True, help="Output MP4 filename or absolute path.")
    parser.add_argument("--clips", nargs="+", required=True, help="Ordered list of clip paths.")
    parser.add_argument("--ffmpeg", default=None, help="Optional explicit ffmpeg binary path.")
    parser.add_argument("--ffprobe", default=None, help="Optional explicit ffprobe binary path.")
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--video-bitrate", default="6200k")
    parser.add_argument("--maxrate", default="6800k")
    parser.add_argument("--bufsize", default="12400k")
    parser.add_argument("--lufs", type=float, default=-14.0)
    parser.add_argument("--work-dir", default=None, help="Optional intermediate build folder.")
    args = parser.parse_args()

    ffmpeg = resolve_binary(args.ffmpeg, "FFMPEG_PATH", "ffmpeg")
    ffprobe = resolve_binary(args.ffprobe, "FFPROBE_PATH", "ffprobe")

    final_out = assemble(
        project_dir=args.project_dir,
        clips=args.clips,
        output_path=args.output,
        ffmpeg=ffmpeg,
        ffprobe=ffprobe,
        width=args.width,
        height=args.height,
        fps=args.fps,
        video_bitrate=args.video_bitrate,
        maxrate=args.maxrate,
        bufsize=args.bufsize,
        target_lufs=args.lufs,
        work_dir=args.work_dir,
    )
    print(f"Assembled clean master: {final_out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
