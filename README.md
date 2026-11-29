# Toonflow 带货漫剧 / 真人短视频 SOP（原生对白直出 · 零字幕版）

An Antigravity **Plugin & Skill** that turns a product (name, selling points, and reference photo) into production-grade **9:16 vertical e-commerce short dramas** (Live-Action Realism, 3D Pixar CG, or Comic styles) inside **Toonflow**, using **`apiMart / gpt-image-2`** for locked character/product assets and **`Toonflow / MiniMax-H3`** for clear direct native Mandarin dialogue with **strictly zero AI or burned-in subtitles**.

---

## 核心特性 / Features

- **四阶段确认闸门（4-Stage Gate SOP）**：
  1. 商品输入 → 先提炼 **3 个痛点切入方向** 供创作者选择；
  2. 选定方向 → 输出 **6 镜 ~45–48 秒** 分镜与对白锁版；
  3. **`gpt-image-2` 资产锚定**：先锁定 1:1 商品纯享图、主角唯一面容卡与 6 镜首帧（目视验图通过后才进入视频）；
  4. **画布物理连线 + `MiniMax-H3` 串行出片**：`45s` 提交检查 + `~8m` 完成回收 + 逐镜抽取 `4×2` 帧图与 `.mp3` 音频双模态验收。
- **实测验证的“零硬字幕”提示词模板**：
  - 固化 **`【画风】【镜头】【构图与配色】【人物】【逐秒】【声音】【约束】`** 结构化模板；
  - 结合**单镜单主讲人**、**前 `1.8s` 静音起势**与**禁切口播特写**规则，稳定避免中文带货口播镜头自动生成白色 AI 硬字幕。
- **全自动后期封装脚本**：
  - 内置 `assemble_clean_master.py`，一键完成 `1080×1920 @ 30fps` 统一、`15ms` 接缝音频淡入淡出、两遍法 **`-14 LUFS`** 响度标准化及 `6.2 Mbps` 封装输出。

---

## 前置环境依赖 / Prerequisites

1. **Antigravity IDE / CLI**（支持读取 `~/.gemini/config/plugins/` 或 `~/.gemini/config/skills/`）
2. **Toonflow 客户端 + `toonflow` MCP 服务**：
   - 需在 Toonflow 内配置可用渠道：**`apiMart`（`gpt-image-2`）** 与 **`toonflow`（`MiniMax-H3`）**
3. **Python 3.10+** 与 **FFmpeg / FFprobe**：
   - 将 `ffmpeg`、`ffprobe` 加入系统环境变量 `PATH`（或通过环境变量 `FFMPEG_PATH` / `FFPROBE_PATH` 或命令行 `--ffmpeg` / `--ffprobe` 参数指定）。

---

## 安装方法 / Installation

### 方式一：作为 Antigravity Plugin 插件安装（推荐）

直接克隆整个仓库到 Antigravity 全局插件目录，支持在界面中统一开关：

**Windows (PowerShell):**
```powershell
git clone https://github.com/Zhaojixu/toonflow-ecommerce-drama.git "$env:USERPROFILE\.gemini\config\plugins\toonflow-ecommerce-drama"
```

**macOS / Linux:**
```bash
git clone https://github.com/Zhaojixu/toonflow-ecommerce-drama.git ~/.gemini/config/plugins/toonflow-ecommerce-drama
```

### 方式二：仅安装其中的 Skill

如果你只想安装为全局或项目级 Skill，拷贝仓库中的 `skills/toonflow-ecommerce-drama` 子目录到：
- 全局：`~/.gemini/config/skills/toonflow-ecommerce-drama`
- 单项目工作区：`<你的项目>/.agents/skills/toonflow-ecommerce-drama`

安装完成后，**新开一个对话**，发送商品名、卖点和产品实拍图并说明制作需求即可自动触发。

---

## 目录结构 / Repository Layout

```text
toonflow-ecommerce-drama/
├── plugin.json
├── LICENSE
├── README.md
└── skills/
    └── toonflow-ecommerce-drama/
        ├── SKILL.md
        ├── references/
        │   ├── style-presets.md
        │   └── zero-subtitle-h3-template.md
        └── scripts/
            └── assemble_clean_master.py
```

---

## License

MIT License
