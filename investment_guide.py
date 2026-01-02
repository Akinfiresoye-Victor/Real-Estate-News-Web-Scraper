from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError
import re
import time



try:
    ue=UserAgent().random
    url="https://www.nigeriahousingmarket.com/guides"
    default_url="https://www.nigeriahousingmarket.com"
    headers={"User-Agent": ue}
    req= Request(url, headers=headers)
    html=urlopen(req)
    bs=BeautifulSoup(html, 'lxml')
    guides_headline=bs.find_all('h1', class_="blog-title")
    headlines=[]
    links=[]
    for guides in guides_headline:
        headline=guides.text.strip()
        headlines.append(headline)
        link=default_url + guides.find('a')['href']
        links.append(link)
    
    print(headlines, '\n')
    print(links, '\n')
except Exception as e:
    print(e)
