# 공공데이터 서비스 크롤링

# 1154510200              서울특별시 금천구 독산동
# https://apis.data.go.kr/1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade
# https://apis.data.go.kr/1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade?LAWD_CD=11545&DEAL_YMD=202510&serviceKey=OUwSlot%252BeCADq1M9zzdj8Sh1Ni9C4Iiaj9VqSEnyvikodjynkoS1hrbUsP6mSENccvTJH%252FDe3s3y7i836Lk7ew%253D%253D

# import requests as req
# import urllib.parse
# from bs4 import BeautifulSoup as bs
# raw = "OUwSlot%2BeCADq1M9zzdj8Sh1Ni9C4Iiaj9VqSEnyvikodjynkoS1hrbUsP6mSENccvTJH%2FDe3s3y7i836Lk7ew%3D%3D"
# service_key = urllib.parse.unquote(raw)
# url = "https://apis.data.go.kr/1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade"
# params = {
#   "LAWD_CD": "11545",                     # 독산동
#   "DEAL_YMD": "202510",
#   "serviceKey": service_key
# }
# try:
  # data = req.get(url, params, timeout=5)
  # print(data.status_code)
  # print(data.url)
#   data_xml = data.text
#   soup = bs(data_xml, "lxml-xml")
  
#   items = soup.select("item")
#   print("거래건수:", len(items))
#   deal = []
#   for i, item in enumerate(items):
#     if item.find("umdNm").get_text(strip=True):
#       umdNm = item.find("umdNm").get_text(strip=True)
#     if item.find("aptNm").get_text(strip=True):
#       aptNm = item.find("aptNm").get_text(strip=True)
#     if item.find("excluUseAr").get_text(strip=True):
#       excluUseAr = item.find("excluUseAr").get_text(strip=True)
#     if item.find("dealAmount").get_text(strip=True):
#       price = item.find("dealAmount").get_text(strip=True)
#       price_int = int(price)
      
#     deal.append(
#       {
#         "순번": i,
#         "법정동": umdNm,
#         "아파트명": aptNm,
#         "전용면적": excluUseAr,
#         "거래금액": dealAmount
#       }
#     )
# except Exception as e:
#   print(e)

# print("거래일자:", params["DEAL_YMD"])
# print("법정동:", params[LAWD_CD])
# for d in deal:
#   for key, value in d.iteams():
#     print(key, ":", value)
#   print()

# JSON 데이터 처리
# import requests as req
# import json
# from bs4 import BeautifulSoup as bs
# url = "https://jsonplaceholder.typicode.com/posts"
# try:
#   data = req.get(url, timeout=5)
#   # print(data.status_code)                             # 200
#   with open("src/crawling/posts.txt", "w", encoding="UTF-8") as f:
#     f.write(data.text)
#   datas = json.load(open("src/crawling/posts.txt", "r", encoding="UTF-8"))
#   # print(type(datas))
#   for data in datas:
#     print(data["id"], "\t", data["title"])
#     print(data["body"], "\n")
# except Exception as e:
#   print(e)

# 크롤링 후 csv 저장
# pandas    DataFrame

## 엑셀데이터 처리