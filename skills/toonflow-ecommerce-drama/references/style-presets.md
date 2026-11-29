# 双画风视觉设定与分镜节奏模板

本参考用于在 Stage 2–3 快速制定「真人写实」或「3D 皮克斯动画」两套画风的 `gpt-image-2` 资产卡与 6 镜分镜骨架。

---

## 1. 两套常用画风资产词库

| 风格 | 核心画风关键词（用于 `gpt-image-2`） | 角色锚点与质感要点 | 适合品类 |
| :--- | :--- | :--- | :--- |
| **真人写实风** | `Photorealistic modern Chinese family photography, warm cozy evening home lighting, 35mm cinema lens, natural skin texture, shallow depth of field, zero text overlays` | 原创年轻中国妈妈（柔和家居针织开衫）+ 5 岁萌娃（纯色/卡通图案家居睡衣），**严格避开明星肖像** | 家庭日化、母婴、洗护、食品、信任背书类 |
| **3D 皮克斯风** | `High-end 3D Pixar-style family animated cinema, stylized large expressive eyes, soft subsurface scattering skin, rich PBR fabric & translucent gel textures, warm golden lighting, zero text overlays` | 夸张灵动大眼微表情、拟人化亮晶晶流体/颗粒质感放大、可配儿童趣味道具（如恐龙牙刷/小鸭子） | 儿童用品、零食、情绪反转爽剧、强视觉亮点类 |

---

## 2. 1:1 商品纯享图生图原则

- 将用户提供的商品实拍图接入 `gpt-image-2` 参考，提示词强调 `strictly preserve exact packaging typography, brand logo, colors, and translucent product details from reference, clean studio/counter background, no extra promo badges or floating text`。
- **必须用 `read_file` 验收**，确认包装正面的品牌名与核心卖点字迹 100% 清晰可读，才允许继续生成带人物的场景首帧。

---

## 3. 通用 6 镜黄金带货节奏（~45–48 秒，单镜单主讲）

| 镜号 | 时长 | 剧情功能 | 画面构图 | 口播分配（单镜单人） |
| :--- | :---: | :--- | :--- | :--- |
| **V01** | `8s` | **3 秒痛点钩子** | 居家真实冲突现场（痛点道具入画） | 角色 A 吐槽痛点 |
| **V02** | `7s` | **抗拒升级/戳痛** | 双人中近景冲突对峙 | 角色 B 抗拒并带出隐忧 |
| **V03** | `7s` | **核心卖点破局** | 产品透明/细节微距特写 | 角色 A 轻声抛出新解法 |
| **V04** | `8s` | **惊喜体验反转** | 主角被产品高颜值/亮点吸引 | 角色 B 惊喜赞叹并主动使用 |
| **V05** | `8s` | **实力背书/实证** | 背景真实使用（含原生环境音）+ 前景持品口播 | 角色 A 讲清核心成分/参数 |
| **V06** | `8s` | **信任收口促单** | 主角合影笑容 + 1:1 商品正对展示 | 角色 A 精准人群呼唤 + 囤货 CTA |
