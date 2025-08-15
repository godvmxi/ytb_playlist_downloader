#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
yt-dlp 播放列表下载器
使用 yt-dlp 下载指定的 YouTube 播放列表到本地目录
"""
import json
import os
import shutil
from yt_dlp import YoutubeDL

# 配置
JSON_FILE = "list.json"   # 播放列表配置文件
YTDLP_BIN = "yt-dlp"           # yt-dlp 可执行文件路径（可改成绝对路径）
AUDIO_FORMAT = "mp3"           # "best" 保留原格式，"mp3" 转成 MP3


# 文件命名模板
OUTPUT_TEMPLATE = "%(title)s - %(artist)s - %(upload_date)s.%(ext)s"

def download_playlist(pl_cfg, download_path, name_format):
    url = pl_cfg["url"]
    os.makedirs(download_path, exist_ok=True)
    archive_file = os.path.join(download_path, "downloaded.txt")

    ydl_opts = {
        "format": "bestaudio[ext=m4a]/bestaudio" ,
        "outtmpl": os.path.join(download_path, name_format),
        "ignoreerrors": True,
        "nooverwrites": True,
        "download_archive": archive_file,
        "addmetadata": True,
        "embedthumbnail": True,
        "noplaylist": False,  # 播放列表下载
        "writethumbnail": False,
        "postprocessors": [],
        "output_na_placeholder": "Unknown",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "m4a",
            "preferredquality": "0"
        }]
    }

    # 转成 mp3
    if pl_cfg["format"].lower() == "mp3":
        ydl_opts["postprocessors"] = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "320",
        }]

    with YoutubeDL(ydl_opts) as ydl:
        print(f"Downloading playlist {url} to {download_path} ...")
        ydl.download([url])

def main():
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        list_config = json.load(f)
        name_format = list_config["name_format"]

        # for pl in list_config["monitors"]:
        #     cache_dir = os.path.join(list_config["cache_path"], pl["dir"])
        #     print("cache_dir:", cache_dir)
            
        #     if not os.path.exists(cache_dir):
        #         os.makedirs(cache_dir)
        #     download_playlist(pl, cache_dir, name_format)
        if os.path.exists(list_config["download_path"]):
            if list_config["download_path"] != list_config["cache_path"]:
                os.makedirs(list_config["download_path"], exist_ok=True)
                shutil.copytree(list_config["cache_path"], list_config["download_path"], dirs_exist_ok=True)

        # target_dir = os.path.join(list_config["download_path"], pl["dir"])
        # print("cache_dir:", target_dir)

if __name__ == "__main__":
    main()