from typing_extensions import override
from downloaders.i_downloader import Downloader
import requests
from bs4 import BeautifulSoup
from tqdm import tqdm
import sys
import base64
import re

class SoundCloudDownloader(Downloader):
    def __init__(self, save_path:str=None):
        super().__init__(**{"save_path": save_path} if save_path else {})
        self.base_url = "https://www.forhub.io/download.php"
        self.session = requests.Session()

    @override
    def download_music(self, url, genre):
        html_text = self.__get_html_text()
        csrf_token = self.__find_csrf_token(html_text)
        download_page = self.__post_form_data(url, csrf_token)
        download_link = self.__find_download_link(download_page)
        music_name = self.__generate_output_filename(url)
        self.__stream_download(download_link, f"{self.save_path}/{genre}/{music_name}.mp3")
        print("Download concluído!")


    def __generate_output_filename(self, url):
        match = re.match(r'^https:\/\/soundcloud\.com\/[a-zA-Z0-9_-]+\/([a-zA-Z0-9_-]+)$', url)
        if match:
            music_name = match.group(1)
            return music_name
        else:
            print("URL inválida")
    
    def __stream_download(self, mp3_url, output_file):      
        # 4️⃣ Faz download do MP3 com progresso
        resp = self.session.get(mp3_url, stream=True)
        total = int(resp.headers.get("content-length", 0))
        with open(output_file, "wb") as f, tqdm(
            desc=output_file,
            total=total,
            unit="B",
            unit_scale=True,
            unit_divisor=1024,
        ) as bar:
            for data in resp.iter_content(chunk_size=1024):
                f.write(data)
                bar.update(len(data))
                
    def __get_html_text(self):
        # 1️⃣ Acessa a página inicial para pegar cookies e CSRF token
        resp = self.session.get(self.base_url)
        if resp.status_code != 200:
            print("Erro ao acessar a página inicial")
            sys.exit(1)
        return resp.text
    
    def __find_csrf_token(self, html):
        # Busca no html o input que está o csrf_token
        # <input type="hidden" name="csrf_token" value="csrf_token_value">
        soup = BeautifulSoup(html, "html.parser")
        csrf_input = soup.find("input", {"name": "csrf_token"})
        if not csrf_input:
            print("Não foi possível encontrar o CSRF token")
            sys.exit(1)

        csrf_token = csrf_input.get("value")
        return csrf_token
    
    def __post_form_data(self, url, csrf_token):
        # Faz o POST para gerar o link do MP3
        post_data = {
            "csrf_token": csrf_token,
            "formurl": url
        }
        post_resp = self.session.post(self.base_url, data=post_data)
        if post_resp.status_code != 200:
            print("Erro ao enviar POST")
            sys.exit(1)
        return post_resp.text
    
    def __find_download_link(self, html):
        # 3️⃣ Extrai o link do MP3 da resposta
        soup = BeautifulSoup(html, "html.parser")
        mp3_tag = soup.find("a", {"id": "downloadMP3"})
        if mp3_tag and mp3_tag.get("href"):
            mp3_url = mp3_tag.get("href")
        else:
            # fallback: procura em data-src
            mp3_url_tag = soup.find("div", {"data-src": True})
            if mp3_url_tag:
                mp3_url = mp3_url_tag["data-src"]
            else:
                print("Não foi possível encontrar o link do MP3")
                sys.exit(1) 
        # 🔑 Decodifica Base64
        mp3_url = base64.b64decode(mp3_url).decode("utf-8")
        return mp3_url






    