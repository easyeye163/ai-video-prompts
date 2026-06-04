#!/bin/bash
# 合并视频片段 + TTS旁白
# Merge video clips with TTS narration

CLIPS_DIR="clips"
FINAL_OUTPUT="output.mp4"

# 1. Generate TTS for each scene
echo "=== Generating TTS narration ==="
for narration_file in narrations/*.txt; do
    clip_id=$(basename "$narration_file" .txt)
    text=$(cat "$narration_file")
    echo "Generating ${clip_id}..."
    python3.13 -m edge_tts \
        --voice "zh-CN-YunxiNeural" \
        --text "$text" \
        --write-media "${CLIPS_DIR}/narration_${clip_id}.mp3"
done

# 2. Merge narration with video for each clip
echo "=== Merging narration with video ==="
for clip in "$CLIPS_DIR"/clip*.mp4; do
    clip_name=$(basename "$clip" .mp4)
    narration="$CLIPS_DIR/narration_${clip_name}.mp3"
    output="$CLIPS_DIR/final_${clip_name}.mp4"

    if [ -f "$narration" ]; then
        ffmpeg -y -i "$clip" -i "$narration" \
            -filter_complex "[0:a]volume=0.25[bg];[1:a]volume=1.3[narr];[bg][narr]amix=inputs=2:duration=first:dropout_transition=2[outa]" \
            -map 0:v -map "[outa]" \
            -c:v copy -c:a aac -b:a 128k \
            -shortest "$output" 2>/dev/null
        echo "Merged: $clip_name"
    else
        cp "$clip" "$output"
        echo "No narration for $clip_name, using original"
    fi
done

# 3. Concatenate all final clips
echo "=== Concatenating clips ==="
> "$CLIPS_DIR/final_concat.txt"
for f in "$CLIPS_DIR"/final_clip*.mp4; do
    echo "file '$f'" >> "$CLIPS_DIR/final_concat.txt"
done

ffmpeg -y -f concat -safe 0 -i "$CLIPS_DIR/final_concat.txt" \
    -c copy -movflags +faststart "$FINAL_OUTPUT"

echo "=== Done: $FINAL_OUTPUT ==="
ffprobe -v quiet -show_entries format=duration,size -of csv=p=0 "$FINAL_OUTPUT"
