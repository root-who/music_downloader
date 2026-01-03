from downloaders.soundcloud_downloader import SoundCloudDownloader
from downloaders.ytb_downloader import YTDownloader
from helpers.music_list_reader import MusicListReader

music_list_reader = MusicListReader()
music_list = music_list_reader.read_music_list("/Users/JP/Projects/python/music_downloader/music_downloader/src/music_list.csv")
for index, row in music_list.iterrows():
    if row["plataform"] in ["youtube", "ytb", "y"]:
        url = str(row['url']).split("&")[0]
        YTDownloader().download_music(url, row["genre"])
    elif row["plataform"] in ["soundcloud", "sc", "s"]:
        SoundCloudDownloader().download_music(row["url"], row["genre"])
    else:
        raise ValueError(f"Plataform {row['plataform']} not recognized.")

