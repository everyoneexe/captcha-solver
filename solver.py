import requests
from bs4 import BeautifulSoup
from openai import OpenAI
import base64

client = OpenAI(
    api_key="API_KEY", 
    base_url="BASE_URL"
)

headers = {
    'User-agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:147.0) Gecko/20100101 Firefox/147.0',
    'Accept-Language': 'tr_TR'
}

session = requests.Session()
response = session.get('https://aolweb.meb.gov.tr/ogrenci_giris.aspx', headers=headers)
response.encoding = 'utf-8_tr-TR'

soup = BeautifulSoup(response.text, 'html.parser')

quotes = []
captcha_img = soup.find('img', id='imgKontrol')

if captcha_img:
    img_url = captcha_img['src']
    captcha_image = (f"https://aolweb.meb.gov.tr/{img_url}")
    print(captcha_image)

captcha_response = session.get(captcha_image)

with open("captcha.png", "wb") as f:
    f.write(captcha_response.content)

with open("captcha.png", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    model="claude-sonnet-4.6",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "resimde ne var görme engelliyim sadece 4 rakamı ver ek açıklama istemiyorum"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{image_data}"
                    },
                },
            ],
        }
    ],
    max_tokens=10,
)

print(response.choices[0].message.content)
