import requests
from bs4 import BeautifulSoup
import whisper

headers = {
    'user-agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:147.0) Gecko/20100101 Firefox/147.0',
    'Accept-Language': 'tr_TR'
}

session = requests.Session()
response = session.get('https://aolweb.meb.gov.tr/ogrenci_giris.aspx', headers=headers)
response.encoding = 'utf-8'

soup = BeautifulSoup(response.text, 'html5lib')
captcha_vc = soup.find('audio', id='aPlayer')

if captcha_vc:
    source_tag = captcha_vc.find('source', type='audio/mpeg')
else:
    print("bulunamadı!")

if source_tag:
    captcha_voice = (f"https://aolweb.meb.gov.tr{source_tag['src']}")

response = session.get(captcha_voice, headers=headers)

if response.status_code == 200:
    with open("captcha.mp3", 'wb') as f:
        f.write(response.content)
else:
    print("indirilemedi")

model = whisper.load_model("medium")
result = model.transcribe("captcha.mp3")
spaced = result['text']

s = spaced.replace(" ", "")

print(s)
