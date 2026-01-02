from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError
import re
import time




try:
    ue=UserAgent().random
    url="https://www.nigeriahousingmarket.com/market-forecasts"
    default_url="https://www.nigeriahousingmarket.com"
    headers={"User-Agent": ue}
    req= Request(url, headers=headers)
    html=urlopen(req)
    bs=BeautifulSoup(html, 'lxml')
    forecast_headlines=bs.find_all('h1', class_="blog-title")
    links=[]
    headlines=[]
    for headline in forecast_headlines:
        link=default_url + headline.find('a')['href']
        headlines.append(headline.text.strip())
        links.append(link)
    print(links)
    print(headlines)
    forecast=bs.find_all("div", class_="col sqs-col-12 span-12")
    for forecast in forecast:
        print(forecast.text.strip()[:-45])
except Exception as e:
    print(e)
