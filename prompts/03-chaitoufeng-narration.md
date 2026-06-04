# 🎙️ 钗头凤·中文旁白脚本 | Chai Tou Feng - Chinese Narration Script

> TTS 引擎：edge-tts | 声音：zh-CN-YunxiNeural | 生成时间：2026-06-04

---

## 旁白文本 | Narration Text

### clip01 — 青梅竹马
```
青梅竹马，两小无猜。在南宋的春日里，年幼的陆游与唐婉在花园中一起读书吟诗，花下相伴，天真烂漫。
```

### clip02 — 喜结连理
```
及至弱冠之年，陆游与唐婉喜结连理。红烛高照，凤冠霞帔，一对璧人拜堂成亲，从此举案齐眉，琴瑟和鸣。
```

### clip03 — 琴瑟和鸣
```
婚后二人恩爱有加，常常在烛光下并肩而坐，挥毫泼墨，诗词唱和。窗外的月光洒在纸上，映照着这世间最美好的时光。
```

### clip04 — 陆母逼休
```
然而，陆母对唐婉心生不满，认为她耽误了儿子的仕途。在母亲的再三逼迫下，陆游百般无奈，只得含泪写下休书，夫妻被迫分离。
```

### clip05 — 离别之痛
```
离别之际，唐婉独坐窗前，月光如水，泪如雨下。曾经的海誓山盟，如今化为泡影。她望着窗外的冷月，肝肠寸断。
```

### clip06 — 孤旅天涯
```
陆游独自游历四方，秋山红叶，古道西风。他身披斗笠，手拄竹杖，行走在蒙蒙细雨中，心中只有唐婉的影子。
```

### clip07 — 重游沈园
```
数年之后，春回大地。陆游重访沈园，园中杨柳依依，桃花灼灼，一切仿佛还是当年模样。然而物是人非，回首已是经年。
```

### clip08 — 沈园偶遇
```
在沈园的石桥之上，陆游与已改嫁赵士程的唐婉不期而遇。四目相对，千言万语涌上心头，却不知从何说起。
```

### clip09 — 悲题壁词
```
陆游悲痛万分，挥毫在沈园墙壁上题下千古绝唱——钗头凤。泪水和墨迹交融，每一笔都刻骨铭心。
```

### clip10 — 壁上题词
```
红酥手，黄縢酒，满城春色宫墙柳。东风恶，欢情薄，一怀愁绪，几年离索。错，错，错。
```

### clip11 — 唐婉和词
```
唐婉读罢壁上题词，泪眼婆娑，心如刀割。她含泪和词一首，题在同一面墙壁之上。自此之后，郁郁寡欢，不久便香消玉殒。
```

### clip12 — 沈园余晖
```
沈园依旧，杨柳依旧，只是那个曾经在花下读书的人已经不在了。一段千古爱情，化作沈园壁上两首词，流传至今，令人唏嘘不已。
```

---

## 生成命令

```bash
# 生成单个旁白
python3.13 -m edge_tts \
  --voice "zh-CN-YunxiNeural" \
  --text "旁白文本" \
  --write-media narration.mp3

# 批量生成（使用 narrations.json）
python3.13 << 'EOF'
import json, subprocess, os
with open("narrations.json") as f:
    narrations = json.load(f)
for clip_id, text in narrations.items():
    outpath = f"narration_{clip_id}.mp3"
    subprocess.run(["python3.13", "-m", "edge_tts",
        "--voice", "zh-CN-YunxiNeural",
        "--text", text,
        "--write-media", outpath])
EOF
```

---

## 音频时长统计

| 场景 | 文件 | 时长 |
|:---|:---|:---:|
| clip01 | narration_clip01.mp3 | 11.4s |
| clip02 | narration_clip02.mp3 | 11.3s |
| clip03 | narration_clip03.mp3 | 11.3s |
| clip04 | narration_clip04.mp3 | 12.4s |
| clip05 | narration_clip05.mp3 | 12.8s |
| clip06 | narration_clip06.mp3 | 10.7s |
| clip07 | narration_clip07.mp3 | 13.2s |
| clip08 | narration_clip08.mp3 | 11.0s |
| clip09 | narration_clip09.mp3 | 10.3s |
| clip10 | narration_clip10.mp3 | 11.5s |
| clip11 | narration_clip11.mp3 | 12.9s |
| clip12 | narration_clip12.mp3 | 12.7s |
| **总计** | | **~141.5s** |
