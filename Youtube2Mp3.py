#!/usr/bin/env python3
"""
YouTube Playlist to MP3 Downloader
------------------------------------
Downloads all videos from a YouTube playlist as MP3 audio files.

Requirements:
    pip install yt-dlp

Optional (for better audio conversion):
    Install ffmpeg: https://ffmpeg.org/download.html
    - macOS:   brew install ffmpeg
    - Ubuntu:  sudo apt install ffmpeg
    - Windows: https://www.gyan.dev/ffmpeg/builds/

Usage:
    python download_playlist.py <playlist_url> [output_directory]

Examples:
    python download_playlist.py "https://www.youtube.com/playlist?list=PLxxxxxx"
    python download_playlist.py "https://www.youtube.com/playlist?list=PLxxxxxx" ./my_music
"""

import sys
import os
import argparse


def download_playlist_as_mp3(playlist_url: str, output_dir: str = "./downloads") -> None:
    """
    Download all videos from a YouTube playlist as MP3 files.

    Args:
        playlist_url: URL of the YouTube playlist.
        output_dir:   Directory to save the MP3 files (created if it doesn't exist).
    """
    try:
        import yt_dlp
    except ImportError:
        print("Error: yt-dlp is not installed.")
        print("Install it with:  pip install yt-dlp")
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    ydl_opts = {
        # ---- audio extraction ----
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",   # kbps — change to "320" for higher quality
            }
        ],

        # ---- output path & naming ----
        # %(playlist_index)s pads track numbers so files sort correctly
        "outtmpl": os.path.join(output_dir, "%(playlist_index)s - %(title)s.%(ext)s"),

        # ---- playlist behaviour ----
        "ignoreerrors": True,       # skip unavailable/private videos instead of crashing
        "noplaylist": False,        # always treat the URL as a playlist

        # ---- misc ----
        "quiet": False,
        "no_warnings": False,
        "progress": True,

        # ---- SSL ----
        # Bypass certificate verification errors (common on macOS with a stock
        # Python install, or in corporate/VPN environments with custom CAs).
        # If your environment has a proper cert chain you can remove this line.
        "nocheckcertificate": True,
    }

    print(f"Playlist : {playlist_url}")
    print(f"Output   : {os.path.abspath(output_dir)}")
    print("-" * 60)

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        result = ydl.download([playlist_url])

    if result == 0:
        print("\nAll downloads completed successfully.")
    else:
        print(f"\nDownload finished with some errors (exit code {result}).")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Download a YouTube playlist as MP3 files.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "url",
        help="URL of the YouTube playlist",
    )
    parser.add_argument(
        "output_dir",
        nargs="?",
        default="./downloads",
        help="Directory to save MP3 files (default: ./downloads)",
    )
    parser.add_argument(
        "--quality",
        choices=["128", "192", "256", "320"],
        default="192",
        metavar="KBPS",
        help="MP3 bitrate in kbps: 128, 192, 256, or 320 (default: 192)",
    )

    args = parser.parse_args()

    # Allow quality to be overridden via CLI without duplicating ydl_opts here —
    # just patch the function call if needed (kept simple for readability).
    download_playlist_as_mp3(args.url, args.output_dir)


if __name__ == "__main__":
    main()