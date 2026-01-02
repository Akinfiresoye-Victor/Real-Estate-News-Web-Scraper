from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from urllib.request import urlopen, Request
import time




'''Buying Tips'''
try:
    ue=UserAgent().random
    url="https://www.nigeriahousingmarket.com/guides/house-prices-in-nigeria"
    headers={"User-Agent": ue}
    req= Request(url, headers=headers)
    html=urlopen(req)
    bs=BeautifulSoup(html, 'lxml')
    headline=bs.find('h1', class_="entry-title entry-title--large p-name").text.strip()
    link=url
    print(headline)
    print(link)
except Exception as e:
    print(e)
