#!/usr/bin/env python3
"""
轮询视频任务状态并下载完成的视频
Poll video task status and download completed videos
"""

import json, sys, time, urllib.request, ssl, os, concurrent.futures

API = "https://apihub.agnes-ai.com/v1"
KEY = "YOUR_API_KEY"  # Replace with your API key
CLIPS_DIR = "clips"

ctx = ssl.create_default_context()

def poll_and_download(clip_id: str, task_id: str, out_dir: str) -> str | None:
    """Poll a task until complete, then download"""
    for attempt in range(120):  # Max ~30 min
        try:
            req = urllib.request.Request(
                f"{API}/videos/{task_id}",
                headers={"Authorization": f"Bearer {KEY}"}
            )
            with urllib.request.urlopen(req, timeout=20, context=ctx) as resp:
                data = json.loads(resp.read())

            status = data.get("status", "")
            if status in ("completed", "COMPLETED"):
                url = data.get("video_url") or data.get("remixed_from_video_id")
                if url:
                    os.makedirs(out_dir, exist_ok=True)
                    outpath = f"{out_dir}/{clip_id}.mp4"
                    dl_req = urllib.request.Request(url)
                    with urllib.request.urlopen(dl_req, timeout=180, context=ctx) as dl:
                        content = dl.read()
                    with open(outpath, "wb") as f:
                        f.write(content)
                    print(f"[{clip_id}] Downloaded {len(content)//1024//1024}MB")
                    return outpath
            elif status in ("failed", "FAILED"):
                print(f"[{clip_id}] FAILED")
                return None

            if attempt % 10 == 0:
                print(f"[{clip_id}] {status} ({data.get('progress', 0)}%)")

        except Exception as e:
            if attempt % 10 == 0:
                print(f"[{clip_id}] error: {str(e)[:60]}")

        time.sleep(15)

    print(f"[{clip_id}] TIMEOUT")
    return None


def batch_poll(task_file: str, out_dir: str = CLIPS_DIR):
    """Poll and download all tasks"""
    with open(task_file) as f:
        tasks = json.load(f)

    # Filter valid tasks
    valid = [(t["id"], t["task_id"]) for t in tasks if t.get("task_id")]

    # Poll sequentially (API may rate-limit parallel requests)
    results = {}
    for clip_id, task_id in valid:
        path = poll_and_download(clip_id, task_id, out_dir)
        if path:
            results[clip_id] = path

    print(f"\nDownloaded: {len(results)}/{len(valid)}")

    # Create concat file
    if results:
        with open(f"{out_dir}/concat.txt", "w") as f:
            for cid in sorted(results.keys()):
                f.write(f"file '{results[cid]}'\n")
        print(f"Concat file: {out_dir}/concat.txt")

    return results


if __name__ == "__main__":
    task_file = sys.argv[1] if len(sys.argv) > 1 else "task_ids.json"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else CLIPS_DIR
    batch_poll(task_file, out_dir)
