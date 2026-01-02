from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError
import re
import time



try:
    ue= UserAgent().random
    url="https://www.nigeriahousingmarket.com/news"
    headers={"User-Agent": ue}
    req= Request(url, headers=headers)
    html=urlopen(req)
    bs=BeautifulSoup(html, 'lxml')
    article_headline_raw=bs.find_all("article", class_="blog-item")
    links=[]
    headlines=[]
    for headline in article_headline_raw:
        news_headlines=headline.find("h1", class_="blog-title").text.strip()
        print(news_headlines)
        news_links=headlines.find('a')['href']
        links.append(news_links)
        headlines.append(news_headlines)
        time.sleep(1)
    
    ue= UserAgent().random
    default_url="https://www.nigeriahousingmarket.com"
    for link in links:
        url=f"{default_url}{link}"
        print(url)
        headers={"User-Agent": ue}
        req= Request(url, headers=headers)
        html=urlopen(req)
        nh=BeautifulSoup(html, 'lxml')
        full_article=nh.find('div', class_="sqs-html-content")
        print(full_article.text.strip())
        time.sleep(1)
except Exception as e:
    print(e)
    article_headline= 'hello'
