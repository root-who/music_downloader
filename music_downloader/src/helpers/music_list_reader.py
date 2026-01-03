import pandas as pd

class MusicListReader:
    def read_music_list(self, file_path) -> pd.DataFrame:
        return pd.read_csv(file_path)