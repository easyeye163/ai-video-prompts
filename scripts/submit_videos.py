#!/usr/bin/env python3
"""
批量提交视频生成任务到 Agnes API
Batch submit video generation tasks to Agnes API
"""

import json, sys, time, urllib.request, ssl

API = "https://apihub.agnes-ai.com/v1"
KEY = "YOUR_API_KEY"  # Replace with your API key

def submit_video(prompt: str, num_frames: int = 241, frame_rate: int = 24,
                 width: int = 1152, height: int = 768) -> dict:
    """Submit a single video generation task"""
    body = json.dumps({
        "model": "agnes-video-v2.0",
        "prompt": prompt,
        "num_frames": num_frames,
        "frame_rate": frame_rate,
        "width": width,
        "height": height
    }).encode()

    req = urllib.request.Request(
        f"{API}/videos",
        data=body,
        headers={
            "Authorization": f"Bearer {KEY}",
            "Content-Type": "application/json"
        }
    )

    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
        return json.loads(resp.read())


def batch_submit(scenes: list[dict], output_file: str = "task_ids.json"):
    """Submit multiple scenes and save task IDs"""
    tasks = []
    for i, scene in enumerate(scenes):
        print(f"[{i+1}/{len(scenes)}] Submitting {scene.get('id', f'scene_{i}')}")
        try:
            result = submit_video(scene["prompt"])
            task_id = result.get("id") or result.get("task_id")
            print(f"  -> task_id={task_id}")
            tasks.append({"id": scene.get("id", f"scene_{i}"), "task_id": task_id, "status": "submitted"})
        except Exception as e:
            print(f"  -> ERROR: {e}")
            tasks.append({"id": scene.get("id", f"scene_{i}"), "task_id": None, "status": "failed"})
        time.sleep(1)

    with open(output_file, "w") as f:
        json.dump(tasks, f, indent=2)

    submitted = sum(1 for t in tasks if t["task_id"])
    print(f"\nSubmitted: {submitted}/{len(scenes)}")
    return tasks


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python submit_videos.py scenes.json")
        sys.exit(1)

    with open(sys.argv[1]) as f:
        data = json.load(f)

    scenes = data.get("scenes", data) if isinstance(data, dict) else data
    batch_submit(scenes)
