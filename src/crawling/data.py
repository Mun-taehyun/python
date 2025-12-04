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
# import pandas as pd
# import requests as req
# from bs4 import BeautifulSoup as bs
# url = "https://www.w3schools.com/html/html_tables.asp"
# try:
#   headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Python-requests"
#   }
#   resp = req.get(url, timeout=5, headers=headers)
#   resp.raise_for_status()                     # 받은 상태코드에 따라서 예외를 발생
# except Exception as e:
#   print(repr(e))                              # Java toString() 출력용 다형성
#                                               # __str__ 또는 __repr__ 호출
# print("크롤링 종료")                                              

# soup = bs(resp.text, "html.parser")
# # print(soup)
# table = soup.select_one("table#customers.ws-table-all")
# # print(table)
# ths = table.select("th")
# titles = []
# for th in ths:
#   print(th.string.strip(), end="\t\t\t\t")
#   titles.append(th.get_text(strip=True))
# print()

# rows = []
# trs = table.select("tr")[1:]
# trs = list(trs)
# # print(trs)
# for i, tr in enumerate(trs):
#   cols = []
#   tds = tr.select("td")
#   print(i, end=" ")
#   for td in tds:
#     print(td.get_text(strip=True), end="\t\t")
#     cols.append(td.get_text(strip=True))
#   rows.append(cols)
#   print()
# # print(titles)
# # print(rows)

# # rows 2차원 List           => Pandas     DataFrame(table 같은거)
# df = pd.DataFrame(rows, columns=titles if titles else None)           # 삼항연산자
# df.to_csv("src/crawling/w3schools.csv", index=False, encoding="UTF-8")
# print(df.head())

## 엑셀데이터 처리
# pip install openpyxl


## Oracle(Django에서는 12버전 이상만 지원) / MySQL
# Python 직접 접근할 일이 없다

import openpyxl
file = "src\\crawling\\지역별 인구 및 인구밀도.xlsx"
wb = openpyxl.load_workbook(file, "r")
# ws = wb.worksheets[0]
ws = wb.active
# print(ws.rows)

datas = []
read_min_row = 29
read_max_rows = 49
read_min_cols = 0
read_max_cols = 11

for row in ws.iter_rows(min_row=read_min_row, max_row=read_max_rows, min_col=read_min_cols, max_col=read_max_cols, values_only=True):
  rows = []
  for i in range(read_max_cols):
    if row[i] is None:
      print("", end="\t")
      rows.append("")
    else:
      print(row[i], end="\t")
      rows.append(row[i])
  datas.append(rows)
  print()

del datas[0]              # 년도 삭제
del datas[0]              # 제목 삭제
# print(datas)

result = [["통계", "2022 인구", "2022 인구밀도", "2023 인구", "2023 인구밀도", "2024 인구", "2024 인구밀도"]]
for i, data in enumerate(datas):
  rows = []
  for j, col in enumerate(data):
    if j not in [1, 2, 3, 4]:
      rows.append(col)
  result.append(rows)
result[1:] = sorted(result[1:], key=lambda x: int(x[5].replace(",", "")), reverse=True)       # 2024년 인구 기준 정렬
print(result)

file = "src/crawling/populatin.xlsx"
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "인구"
for i, row in enumerate(result):
  for j, cell in enumerate(row):
    ws.cell(row=i+1, column=j+1, value=cell)
wb.save(file)
print("파일 저장 완료")

import pandas as pd
df = pd.read_excel(file)
print(df)

  