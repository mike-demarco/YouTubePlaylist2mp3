usage: Youtube2Mp3.py [-h] [--quality KBPS] url [output_dir]

Download a YouTube playlist as MP3 files.

positional arguments:
  url             URL of the YouTube playlist
  output_dir      Directory to save MP3 files (default: ./downloads)

options:
  -h, --help      show this help message and exit
  --quality KBPS  MP3 bitrate in kbps: 128, 192, 256, or 320 (default: 192)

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
