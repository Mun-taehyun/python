# 네이버 환율 실시간
# from bs4 import BeautifulSoup as bs
# import urllib.request as req
# import time

# while True:
#   url = "https://finance.naver.com/marketindex/exchangeList.naver"
#   data = req.urlopen(url).read().decode("euc-kr")

#   with open("src/crawling/exchange.txt", "w", encoding="UTF-8") as f:
#     f.write(data)

#   print("현재시각:", time)
#   soup = bs(data, "html.parser")
#   exchanges = soup.select("tbody tr")
#   for i in range(len(exchanges)):
#     # print(exchange)
#     name = exchanges[i].select_one("td.tit").get_text(strip=True)
#     print("[[", name, "]]")
#     standard = exchanges[i].select_one("td.sale").get_text(strip=True)
#     print("기준 환율: ", standard)
#     tds = exchanges[i].select("td")
#     print("현찰 살때:", tds[2].get_text(strip=True))
#     print("현찰 팔때:", tds[3].get_text(strip=True))
#     if i == 3: break
#   time.sleep(5)

# 다음 최신 기사
from bs4 import BeautifulSoup as bs
import urllib.request as req
import time

url = "https://news.daum.net/"
data = req.urlopen(url).read().decode("UTF-8")
soup = bs(data, "html.parser")
articles = soup.select("ul.list_newsheadline2 li a")
for i, article in enumerate(articles):
  if i > 8: break
  title = article.select_one("div.cont_thumb strong.tit_txt").get_text(strip=True)
  print("[[", title, "]]")
  article_url = article["href"]
  article_data = req.urlopen(article_url).read().decode("utf-8")
  article_soup = bs(article_data, "html.parser")
  ps = article_soup.select("section p")
  for i, p in enumerate(ps):
    if p.string != None:
      for line in p.contents:
        if line in ["▶제보는 카톡 okjebo", "Copyright"]:
          continue
        if str(line).startswith("Copyright"):
          continue
        if str(line).find("@") != -1:
          continue
        print(line)
  print()