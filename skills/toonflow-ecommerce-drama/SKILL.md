---
name: toonflow-ecommerce-drama
description: >-
  End-to-end 9:16 vertical e-commerce short-drama production SOP in Toonflow using
  apiMart gpt-image-2 for locked visual assets and Toonflow MiniMax-H3 for direct
  native Chinese dialogue with strictly zero AI or burned-in subtitles. Use when the
  user wants to turn a product (name, selling points, and/or reference photo) into a
  single-style or multi-style (live-action, 3D Pixar, or comic) Toonflow short-drama
  promo video following the 4-stage gate workflow.
---

# Toonflow 漫剧/真人带货短视频全流程 SOP（原生对白直出 · 零字幕版）

本 Skill 固化「选品痛点策划 → 剧本锁版 → `gpt-image-2` 专属资产与首帧 → `MiniMax-H3` 画布物理连线直出原生中文对白 → FFmpeg 纯净成片封装」全流程。

> **默认声音与字幕模式**：**原生对白直出 + 全程零字幕**（`MiniMax-H3` 原生人声 `generateAudio: true`，不使用外部 TTS/edge-tts 配音，不让 AI 烧录字幕，后期也不压制 ASS/SRT 字幕）。仅当用户明确要求「纯环境音/ASMR 留给剪映加字」时，才切换为无台词 ASMR 模式。

---

## 阶段一：收图建案与 3 方向痛点策划（确认闸门 1）

1. 接收用户提供的**商品名称、核心卖点与实物参考图**。
2. 先提炼 **3 个截然不同的强共鸣剧情切入点**（痛点反差 / 家庭冲突 / 场景逆转等）供用户挑选。
3. **强制停顿**：在用户明确选定 1 个切入方向（以及是否做单版或如「真人写实 + 3D皮克斯」双版）之前，**严禁**跳过策划直接写定稿剧本或生图。

---

## 阶段二：吸睛剧本与 6 镜分镜设计（确认闸门 2）

1. 围绕选定切入点，设计 **6 镜 / 约 45–50 秒** 竖屏剧情分镜（黄金前 3 秒钩子 → 痛点放大 → 视觉破局 → 情绪反转 → 卖点实证 → 信任收口）。
2. 每镜台词按 **单镜单主讲人** 设计（避免 7–8 秒内双人对白互怼或“正脸配画外音”触发 AI 字幕）。
3. **强制停顿**：剧本与分镜表必须获得用户确认锁版后，才能建工程生图；严禁复用旧方案残余资产。

---

## 阶段三：专属工程、资产生成与目视验图

1. **建立独立工程与画布**：
   - 将商品原图复制进项目 `assets/` 目录；每套画风各自独立一张 Toonflow 画布（如 `商品名_真人风.json`、`商品名_3D皮克斯风.json`）。
   - 参考 [style-presets.md](./references/style-presets.md) 编写各画风提示词。
2. **强制使用 `apiMart / gpt-image-2`（`1K`, `9:16`）**：
   - 先生成并锁定：**1:1 商品纯享图**、**主角唯一正脸定妆卡**（禁止使用明星/真实代言人肖像）、以及 **6 镜分镜首帧 `S01–S06`**。
   - **视觉核验铁律**：每张资产图生成后必须用 `read_file` 查看原图，确认人脸稳定、产品包装字迹清晰不变形后，再连入视频节点。
3. **画布物理连线**：
   - 在激活画布中用 `connectNodes` 将首帧图物理连入对应的 **`Toonflow / MiniMax-H3`** 视频节点（`768p`、`9:16`、`imageReference` 模式、`generateAudio: true`）。
   - 保持每条视频节点 `duration` 与提示词中标明的秒数严格一致。

---

## 阶段四：MiniMax-H3 零字幕提示词、串行渲染与双模态质检

1. **零字幕提示词硬标准**：
   - 全部视频节点必须套用 [zero-subtitle-h3-template.md](./references/zero-subtitle-h3-template.md) 中的 **`【画风】【镜头】【构图与配色】【人物】【逐秒】【声音】【约束】`** 结构。
   - 核心防字幕四要素：**单镜不断切**（尽量 `I2VA` 单图连续镜）、**单镜单主讲**、**前 `1.8s` 静音动作起势 + 句尾静音收口**、**禁写诱发文字生成的负面词**（不要写“不要飘汉字/横幅”等词汇，仅用 `No subtitles, captions, or other on-screen text.`）。
2. **严格串行生成与防卡死监控**：
   - 同一时间**只启动 1 个 `MiniMax-H3` 视频任务**（`nodeTools` 调用 `node:generateVideo`）。
   - 提交后 **45 秒** 用 `node:getGenerationStatus` 确认状态为 `running`（防止立即 `fetch failed` 空等）。
   - 预约 **8 分钟** 定时唤醒查询完成态；若超过 ~15–16 分钟仍 `running` 且 `resumable: true`，执行 `node:cancelGeneration` 并微调提示词至少 1 词后重跑。
3. **逐镜双模态验收（不得跳过）**：
   - 每条视频 `succeeded` 后，立即运行 `ffprobe` + `ffmpeg` 导出 `fps=1,scale=270:480,tile=4x2` 拼图与 `.mp3` 音频，并用 `read_file` **同时看图与听音**：
     - 画面：100% 无白色字幕条/乱码汉字、产品文字未畸变、角色未换脸；
     - 声音：中文发音准确饱满、无吞字爆音、情绪贴合人设。
   - 任一镜不达标则立刻微调提示词并单独重出，合格后才推进下一镜。

---

## 阶段五：本地 FFmpeg 封装成片与终审交付

1. 调用内置脚本 [assemble_clean_master.py](./scripts/assemble_clean_master.py) 将全部通过质检的镜头封装为交付级 9:16 成片：
   ```bash
   python "<SKILL_DIR>/scripts/assemble_clean_master.py" \
     --project-dir "/path/to/project" \
     --output "ProductName_Style_9x16.mp4" \
     --clips "assets/.../v1.mp4" "assets/.../v2.mp4" ... "assets/.../v6.mp4"
   ```
   - 规格：`1080×1920`、`30 fps`、`yuv420p`、H.264 `6.2 Mbps` 目标码率、`48000 Hz` 立体声 `192k AAC`、接缝 `15 ms` 音频微淡入/淡出、两遍法 `-14 LUFS` 响度标准化、**零字幕烧录**。
2. **整片终审**：对成片运行 `ffprobe` 校验码率/分辨率/时长，并导出整片 `fps=0.5,scale=270:480,tile=6x4` 网格图与全片 `.mp3`，用 `read_file` 复检全片接缝与人声一致性后，向用户交付可点击的成品路径。
