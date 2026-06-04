# 🎬 AI Video Prompts & Effects Gallery

> AI 视频提示词库与生成效果展示 | AI Video Prompt Library & Generated Effects Showcase

---

## 📋 视频作品总览 | Video Works Overview

| # | 作品名称 | 时长 | 分辨率 | 场景数 | TTS旁白 | MP4下载 | 提示词 |
|:---:|:---|:---:|:---:|:---:|:---:|:---|:---|
| 1 | 🪐 神奇的火星世界 | 50s | 1152×768 | 5 | ❌ | [⬇ 下载](videos/magical_mars_world.mp4) | [提示词](prompts/01-magical-mars-world.md) |
| 2 | 🏯 钵头凤·纯画面版 | 2m00s | 1152×768 | 12 | ❌ | [⬇ 下载](videos/chaitoufeng_pure.mp4) | [提示词](prompts/02-chaitoufeng-lu-you.md) |
| 3 | 🏯 钵头凤·连续旁白版 | 2m00s | 1152×768 | 12 | ✅ edge-tts 连续合成 | [⬇ 下载](videos/chaitoufeng_continuous.mp4) | [旁白脚本](prompts/03-chaitoufeng-narration.md) |

---

## 🔧 技术栈 | Tech Stack

| 组件 | 工具 | 说明 |
|:---|:---|:---|
| 视频生成 | Agnes API (`agnes-video-v2.0`) | `POST /v1/videos` 异步任务模式 |
| 中文语音 | edge-tts (`zh-CN-YunxiNeural`) | 微软Edge免费TTS |
| 视频合并 | ffmpeg (`concat demuxer`) | H.264+AAC 流复制 |
| 音频混音 | ffmpeg (`amix filter`) | 背景音20% + 连续旁白120% |
| 存储分发 | MinIO (`aibbs` bucket) | S3兼容对象存储 |
| 版本管理 | GitHub | 提示词 + MP4 文件托管 |

---

## 📖 使用说明 | Usage Guide

### 1. Agnes 视频生成 API

```bash
# 提交视频生成任务
curl -X POST "https://apihub.agnes-ai.com/v1/videos" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "agnes-video-v2.0",
    "prompt": "Your video prompt here...",
    "num_frames": 241,
    "frame_rate": 24,
    "width": 1152,
    "height": 768
  }'

# 查询任务状态
curl "https://apihub.agnes-ai.com/v1/videos/{task_id}" \
  -H "Authorization: Bearer YOUR_API_KEY"
```

**参数说明：**

| 参数 | 类型 | 说明 | 推荐值 |
|:---|:---|:---|:---|
| `model` | string | 固定值 | `agnes-video-v2.0` |
| `prompt` | string | 视频描述 | 英文，50-200词 |
| `num_frames` | int | 帧数（需满足 8n+1） | 241 (10s) / 441 (18s) |
| `frame_rate` | int | 帧率 | 24 |
| `width` | int | 宽度 | 1152 |
| `height` | int | 高度 | 768 |

### 2. 中文 TTS 旁白生成

```bash
# 安装 edge-tts
pip install edge-tts

# 生成中文旁白
edge-tts --voice "zh-CN-YunxiNeural" \
  --text "旁白文本内容" \
  --write-media narration.mp3
```

**可选中文声音：**

| 声音ID | 类型 | 适用场景 |
|:---|:---|:---|
| `zh-CN-YunxiNeural` | 男声 | 故事旁白、纪录片 |
| `zh-CN-XiaoxiaoNeural` | 女声 | 温柔旁白、抒情 |
| `zh-CN-YunjianNeural` | 男声 | 新闻播报、严肃 |

### 3. 视频合并与混音

```bash
# 合并多个视频片段
ffmpeg -f concat -safe 0 -i concat.txt -c copy output.mp4

# 【推荐】连续TTS合成流程：
# 1. 将所有旁白文本合并为一段完整文本，单次调用 edge-tts
# 2. 如需匹配视频时长，用 atempo 调速
# 3. 一次性混音到完整视频（无断点）

# 单次生成完整旁白（无断点）
python3.13 -m edge_tts \
  --voice "zh-CN-YunxiNeural" \
  --text "完整旁白文本，所有场景用句号分隔" \
  --write-media full_narration.mp3

# 调速匹配视频时长（137s -> 120s）
ffmpeg -i full_narration.mp3 -filter:a "atempo=0.876" -c:a aac -b:a 128k narr_scaled.m4a

# 一次性混音到完整视频
ffmpeg -i full_video.mp4 -i narr_scaled.m4a \
  -filter_complex "[0:a]volume=0.2[bg];[1:a]volume=1.2[narr];[bg][narr]amix=inputs=2:duration=first:dropout_transition=3[outa]" \
  -map 0:v -map "[outa]" -c:v copy -c:a aac -b:a 128k -shortest output.mp4
```

---

## 📁 目录结构 | Directory Structure

```
ai-video-prompts/
├── README.md                          # 本文件 - 首页总览
├── prompts/                           # 提示词库
│   ├── 01-magical-mars-world.md       # 火星世界场景提示词
│   ├── 02-chaitoufeng-lu-you.md       # 钗头凤视频提示词
│   └── 03-chaitoufeng-narration.md    # 钗头凤中文旁白脚本
├── scripts/                           # 自动化脚本
│   ├── submit_videos.py               # 批量提交视频任务
│   ├── poll_and_download.py           # 轮询下载视频
│   └── merge_with_tts.sh              # 合并视频+TTS旁白
└── videos/                            # MP4 视频文件（GitHub托管）
    ├── magical_mars_world.mp4         # 火星世界视频
    ├── chaitoufeng_pure.mp4            # 钵头凤·纯画面版
    └── chaitoufeng_continuous.mp4       # 钵头凤·连续旁白版
```

---

## 🌟 最佳实践 | Best Practices

### 提示词编写技巧

1. **语言**：使用英文提示词（Agnes API 对英文理解更准确）
2. **结构**：`场景描述 + 氛围/光影 + 风格/画质`
3. **长度**：每个场景 50-150 词为最佳
4. **避免**：避免 "blurry, low quality, watermark" 等负面描述

### 视频生成参数

| 目标时长 | num_frames | frame_rate | 实际时长 |
|:---:|:---:|:---:|:---:|
| 5秒 | 121 | 24 | ~5.0s |
| 10秒 | 241 | 24 | ~10.0s |
| 15秒 | 361 | 24 | ~15.0s |
| 18秒 | 441 | 24 | ~18.4s |

### TTS 连续合成最佳实践

- **单次调用** edge-tts 生成完整旁白（所有场景文本合并为一段），避免多段拼接产生的断点
- 如旁白总时长超过视频时长，用 `atempo` 滤镜调速匹配
- `atempo` 范围 0.5-2.0，超过此范围需链式调用（如 `atempo=0.5,atempo=0.9`）
- 混音时 `dropout_transition=3` 设置3秒交叉淡入淡出，过渡更自然

### 视频拼接策略

- 单个片段建议 10 秒（241 帧），生成质量稳定
- 2 分钟视频 = 12 个片段 × 10 秒
- 使用 `concat demuxer` 流复制避免重编码质量损失
- 不同片段间 codec 参数需一致（同一模型生成的通常一致）
- MP4 文件可直接放在 GitHub 仓库（<100MB），自动生成下载链接

---

## 📝 许可 | License

MIT License

---

## 🤝 贡献 | Contributing

1. Fork 本仓库
2. 在 `prompts/` 目录添加新的提示词 `.md` 文件
3. 更新 `README.md` 中的作品总览表格
4. 提交 Pull Request
