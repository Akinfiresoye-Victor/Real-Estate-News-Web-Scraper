from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError
import re
import time





'''Legal Updates'''
try:
    ue=UserAgent().random
    url="https://www.mondaq.com/nigeria/real-estate-and-construction/construction-planning"
    defaul_url="https://www.mondaq.com"
    headers={"User-Agent": ue}
    req= Request(url, headers=headers)
    html=urlopen(req)
    bs=BeautifulSoup(html, 'lxml')
    legal_headline=bs.find_all('a', class_="articlePanel-link articlePanel-article")
    headlines=[]
    summaries=[]
    links=[]
    for headline in legal_headline:
        headline=headline['title']
        headlines.append(headline)
    for summary in legal_headline:
        legal_summary=summary.find('div', class_="articlePanel-summary")
        summary=legal_summary.text.strip()
        summaries.append(summary)
    for link in legal_headline:
        link=defaul_url + link['href']
        links.append(link)
    print(headlines, '\n')
    print(summaries, '\n')
    print(links)
except Exception as e:
    print(e)
