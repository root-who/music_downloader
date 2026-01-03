class Downloader:
    def __init__(self, save_path="/Users/JP/Documents/Musics"):
        self.save_path = save_path

    def download_music(self, url, genre):
       raise NotImplementedError("This method should be overridden by subclasses")