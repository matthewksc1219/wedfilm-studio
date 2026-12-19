#!/usr/bin/env python3
"""專業交付版渲染：將緣影工坊輸出嘅 WebM（預覽版）轉成 MP4 H.264+AAC，
1920x1080、loudnorm 目標 -14 LUFS、faststart，適合婚宴大螢幕播放。
用法: python3 render_mp4.py input.webm output.mp4 [--4k]
需要系統安裝 ffmpeg。WebCodecs 直出 MP4 需額外 muxer 同瀏覽器支援不一，
v1 採用 FFmpeg 路線保證質素同相容性。"""
import subprocess, sys, shutil
def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    if not shutil.which("ffmpeg"):
        print("找不到 ffmpeg，請先安裝：https://ffmpeg.org/download.html"); return 1
    inp, out = sys.argv[1], sys.argv[2]
    scale = "3840:2160" if "--4k" in sys.argv else "1920:1080"
    cmd = ["ffmpeg","-y","-i",inp,
           "-vf",f"scale={scale}:force_original_aspect_ratio=decrease,pad={scale}:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p",
           "-c:v","libx264","-profile:v","high","-crf","18","-preset","medium",
           "-af","loudnorm=I=-14:TP=-1.5:LRA=11",
           "-c:a","aac","-b:a","192k","-movflags","+faststart",out]
    print(" ".join(cmd)); return subprocess.call(cmd)
if __name__ == "__main__":
    raise SystemExit(main())
