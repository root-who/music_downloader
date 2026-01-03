
from typing_extensions import override
from downloaders.i_downloader import Downloader
import yt_dlp


class YTDownloader(Downloader):
    def __init__(self, save_path:str=None):
        super().__init__(**{"save_path": save_path} if save_path else {})

    @override
    def download_music(self, url, genre):
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': f'{self.save_path}/{genre}/%(title)s.%(ext)s',
            'noplaylist': True,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            print(f"Downloaded: {url}")
        except Exception as e:
            print(f"An error occurred: {e}")