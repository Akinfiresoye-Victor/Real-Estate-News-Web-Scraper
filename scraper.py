from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError
import re
import time



news_count=0
invest_count =0
buying_count=0
market_count=0
legal_count=0




'''Real estate news'''
try:
    ue= UserAgent().random
    url="https://www.nigeriahousingmarket.com/news"
    headers={"User-Agent": ue}
    req= Request(url, headers=headers)
    html=urlopen(req)
    bs=BeautifulSoup(html, 'lxml')
    article_headline_raw=bs.find_all("article", class_="blog-item")
    article_list=[]
    for i in article_headline_raw:
        article_list.append(i.find("h1", class_="blog-title").text.strip())
    for o in article_list:
        print('Articles Headline')
        print(o)
        news_count+=1
        time.sleep(1)
except Exception as e:
    print(e)
    article_headline= 'hello'





'''Market Forecast'''
try:
    ue=UserAgent().random
    url="https://www.nigeriahousingmarket.com/market-forecasts/nigeria-real-estate-2026"
    headers={"User-Agent": ue}
    req= Request(url, headers=headers)
    html=urlopen(req)
    bs=BeautifulSoup(html, 'lxml')
    forecast_headline=bs.find_all('h1', class_="entry-title entry-title--large p-name")
    for headline in forecast_headline:
        print(headline.text.strip())
        market_count+=1
    forecast=bs.find_all("div", class_="col sqs-col-12 span-12")
    for forecast in forecast:
        print(forecast.text.strip()[:-45])
except Exception as e:
    print(e)






'''Buying Tips'''
try:
    ue=UserAgent().random
    url="https://www.nigeriahousingmarket.com/guides/house-prices-in-nigeria"
    headers={"User-Agent": ue}
    req= Request(url, headers=headers)
    html=urlopen(req)
    bs=BeautifulSoup(html, 'lxml')
    tips_headline=bs.find_all('h1', class_="entry-title entry-title--large p-name")
    for tips in tips_headline:
        print(tips.text.strip())
        buying_count+=1
    tips=bs.find("div", class_="sqs-layout sqs-grid-12 columns-12")
    print(tips.text.strip())
except Exception as e:
    print(e)




'''Legal Updates'''
try:
    ue=UserAgent().random
    url="https://www.mondaq.com/nigeria/real-estate-and-construction/construction-planning"
    headers={"User-Agent": ue}
    req= Request(url, headers=headers)
    html=urlopen(req)
    bs=BeautifulSoup(html, 'lxml')
    legal_headline=bs.find_all('a', class_="articlePanel-link articlePanel-article")
    print('Headline Time')
    for headlines in legal_headline:
        print(headlines['title'])
        legal_count+=1
        time.sleep(1)
    print('Summary time')
    for summary in legal_headline:
        legal_summary=summary.find('div', class_="articlePanel-summary")
        print(legal_summary.text.strip())
        time.sleep(1)
except Exception as e:
    print(e)
    





'''Investment Guides'''
try:
    ue=UserAgent().random
    url="https://www.nigeriahousingmarket.com/guides"
    headers={"User-Agent": ue}
    req= Request(url, headers=headers)
    html=urlopen(req)
    bs=BeautifulSoup(html, 'lxml')
    guides_headline=bs.find_all('h1', class_="blog-title")
    for guides in guides_headline:
        print(guides.text.strip())
        invest_count+=1
        time.sleep(1)
except Exception as e:
    print(e)

#TODO Scrape the names, dates and read time if possible use AI to generate a read time



print(news_count)
print(buying_count)
print(legal_count)
print(invest_count)
print(market_count)
