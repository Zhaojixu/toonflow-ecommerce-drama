# MiniMax-H3 零硬字幕提示词模板与避坑规范

以下模板已在「真人写实风」与「3D 皮克斯风」双版本带货全流程中实测验证，能够稳定实现 **原生中文对白清晰直出 + 100% 零白色 AI 字幕**。

---

## 1. 标准结构化提示词模板（直接复用）

将以下 7 段结构写入 Toonflow 视频节点的 `node:setPrompt`（`{{ref 1}}` 对应画布连入的当前分镜首帧图）：

```text
【画风】
<风格声明：例如 Realistic modern Chinese family drama film. Warm evening indoor lighting. 或 High-end 3D Pixar-style family animated cinema. Warm cozy evening indoor lighting, rich PBR textures, no text overlays.>
【镜头】
<N> seconds, vertical 9:16, a steady <shot size: medium shot / medium close-up / macro close-up> starting cleanly from {{ref 1}}.
One continuous shot without camera movement or cuts.
【构图与配色】
<描述首帧画面主体站位、服装配色、环境光线，以及手里/桌上的核心商品外观与状态。>
【人物】
<唯一说话人 (S1 或 S2) 的形象、站位与音色要求；其余在场人物明确标明 remains silent / remains completely silent。>
【逐秒】
0–1.8 seconds:
Starting from {{ref 1}}, <纯动作铺垫与环境声，例如捂嘴躲避、微倾管身看爱心反光、刷牙泡沫细节>. Complete silence except <quiet room ambience / gentle toothbrushing sound>.
1.8–<T_end> seconds:
<说话人行为与神态>，says clearly:
<d>[Chinese] <单句精炼中文口播台词></d>
<T_end>–<N> seconds:
<说话人闭嘴微笑/保持收尾动作，其余人物保持姿势>。Neither person speaks again.
【声音】
Clear Mandarin <child / mother> dialogue in the foreground.
<环境音描述，例如 Quiet home living room ambience and soft fabric rustle.> No background music.
【约束】
Only the sentence inside the dialogue tag is spoken.
Do not read character descriptions, directions, labels, or instructions aloud.
No subtitles, captions, or other on-screen text.
```

---

## 2. 经实测总结的防字幕四条铁律

1. **单镜单主讲人（最核心）**：
   - 7–8 秒同一镜头内出现两个人来回对白（`<d>S2</d>` + `<d>S1</d>`），或“画面中小孩/商品特写 + 妈妈画外音旁白（`off-screen voiceover`）”时，MiniMax-H3 极易模仿抖音带货/国产动画惯例自动生成底部白字字幕。
   - **解法**：每镜严格只留 **1 个 `<d>[Chinese] ... </d>`**，让对话轮次分布在相邻不同镜头之间。
2. **避免同镜内从商品微距硬切到单人口播特写**：
   - 2 镜拼接（`[Shot 1]` 商品图 → `[Shot 2]` 切给单人微笑讲台词）会触发带货口播模板并激活字幕。
   - **解法**：商品微距镜保持 `I2VA` 单图连贯运动（手轻晃管身/推近微距），直接伴随轻柔对白或把人物出镜放到下一镜。
3. **影视叙事语境替代电商广告黑话**：
   - 使用 `family drama film`、`quiet room tone`、`unedited cinema footage`；避免在视频提示词中出现 `e-commerce`、`retail ad`、`voiceover`、`subtitles bar`、`floating Chinese characters`、`banners` 等反而会唤醒文字渲染权重的词。
   - 约束段保持极简英文禁令：`No subtitles, captions, or other on-screen text.`
4. **节点时长与首尾留白匹配**：
   - 用 `getCanvasNodes` / `node:getConfig` 核对节点 `duration`（如 `7` 或 `8` 秒），确保【镜头】与【逐秒】总时长一致，且 `0–1.8s` 先做无台词动作起势，防止第 0 秒直接张嘴把字幕“抢跑”烧进第一帧。

---

## 3. Toonflow MCP 操作注意事项

- 多画布项目操作前先调 `switchCanvas` 切换激活画布，并在 `target` 中显式传入 `canvasId`，防止出现 `目标画布已切换` 或节点找不到。
- 修改提示词使用 `node:setPrompt`；修改时长/分辨率/比例须先查 `node:getConfig` 再调 `node:setConfig`；断开多余连线用 `getCanvasEdges` + `deleteEdges`。
