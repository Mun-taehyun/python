from bs4 import BeautifulSoup as bs

# Server HTML 응답 -> Client 문자열 응답 -> HTML로 변경
# 문자열
html = """
    <html>
        <head>
            <meta charset="utf-8">
            <title>HTML Test</title>
        </head>
        <body>
            <h2> HTML 연습 </h2>
            <p id="first" class="point"> 짜장면 </p>
            <p class="point"> 짬뽕 </p>
            <p class="strong"> 탕수육 </p>
            <p id="second"> 울면 </p>
        </body>
    </html>    
"""
# 문자열 -> HTML로 변경
soup = bs( html, "html.parser" )                    # soup Document 최상위 객체
# find()
# title = soup.find( "h2" ).contents                # << [' HTML 연습 '] >>
title = soup.find( "h2" ).string                    # <<  HTML 연습  >>
print( "<<", title, ">>" )      
print( "<<", soup.html.body.h2.string, ">>" )       # <<  HTML 연습  >>

h2 = soup.find( "h2" )
body = h2.parent
print( body )                                       # <body> ~ </body>
html = body.parent
print( html )                                       # <html> ~ </html>
 
for child in html.children :
    print( "child :", child )                       # <head></head>   <body></body>

p1 = h2.next_sibling.next_sibling
print( "p1 :", p1.string )                          # 짜장면
p2 = p1.next_sibling.next_sibling
print( "p2 :", p2.string )                          # 짬뽕
p1 = p2.previous_sibling.previous_sibling
print( "p1 :", p1.string )                          # 짜장면

# find_all()
ps = soup.find_all( "p" )
for p in ps :
    print( "p :", p.string )

# findChild()               DOM firstChild
head = html.findChild()
print( "head : ", head.findChild() )                    # <meta charset="utf-8"/>

# CSS               Selector      id #                        class .
# JavaScript        DOM           document.getElementById()   document.querySelector()
# React             Component     useRef
# Python            Object        find( id="" ) find_all()    find( class_="" )  

# id 선택자
p1 = soup.find( id="first" )
print( "p1 :", p1.string )                              # 짜장면
p4 = soup.find( id="second" )
print( "p4 :", p4.string )                              # 울면

# class 선택자
p3 = soup.find( class_="strong" )
print( "p3 :", p3.string )                              # 탕수육

# soup.find( class_="point" )                           # 짜장면 첫 번째 하나만
for p in soup.find_all( class_="point" ) :              # 짜장면 짬뽕 
    print( "ps :", p.string )                   

p1 = soup.find( id="first", class_="point" )      
print( "p1 :", p1.string )                              # 짜장면

# select_one()              CSS 선택자 사용가능
h2 = soup.select_one( "body h2" )                       # 자손선택자
print( "h2 :", h2.string )                              # HTML 연습              
h2 = soup.select_one( "body > h2" )                     # 자식선택자
print( "h2 :", h2.string )                              # HTML 연습              
p1 = soup.select_one( "p#first.point" )
print( "p1 :", p1.string )                              # 짜장면
p4 = soup.select_one( "#second" )
print( "p4 :", p4.string )                              # 울면

# select()                  CSS 선택자 사용가능
for p in soup.select( "p.point" ) :
    print( "p :", p.string )                            # 짜장면 짬뽕


### Crawling ###
## RSS ##
# XML #
# 기상청 RSS                https://www.weather.go.kr/w/pop/rss-guide.do
# https://www.kma.go.kr/repositary/xml/fct/mon/img/fct_mon1rss_108_20251127.xml

import urllib.request as req
print( "\n[[ 기상청 중기예보 RSS ]]" )
url = "https://www.kma.go.kr/repositary/xml/fct/mon/img/fct_mon1rss_108_20251127.xml"
data = req.urlopen( url ).read().decode( "utf-8" )
with open( "src/crawling/kmarss.txt", "w", encoding="utf-8" ) as f :
    f.write( data )

# soup = bs( data, "html.parser" )              # html.parser 경고
# pip install lxml
soup = bs( data, "lxml-xml" )            
# title = soup.find( "title" ).string
ctitle = soup.select_one( "channel title" ).string
print( "[[", ctitle ,"]]" )                     # [[ 기상청 육상 장기예보 1개월 전망 ]]

ititle = soup.select_one( "item title" ).string
print( "[", ititle ,"]" )                       # [ 1개월전망 전국 - 2025년 11월 27일 11시  발표 ]

htitle = soup.select_one( "header title" ).string
print( htitle )                                 # 1개월전망
date = soup.select_one( "header date" ).string
print( date )                                   # 2025년 12월 8일 ~ 2026년 1월 4일

local_ta = soup.find_all( "local_ta" )
for local in local_ta:
    print( local.local_ta_name.string )
    weeks = local.find_all("week_local_ta")
    for i, week in enumerate(weeks, start=1):
        normalYear = week.find(f"week{i}_local_ta_normalYear").get_text(strip=True)
        similarRange = week.find(f"week{i}_local_ta_similarRange").get_text(strip=True)
        print(i, "주차 평년기온:", normalYear, end="\t")
        print(i, "주차 평년기온 유사범위:", similarRange)




#                       <local_ta>
#						    <local_ta_name><![CDATA[ 전국(제주도,북한제외) ]]></local_ta_name>
#						    <week_local_ta>
# 1주차 지역 기온 평년값            <week1_local_ta_normalYear>0.9</week1_local_ta_normalYear> 
# 1주차 지역 기온 평년비슷범위       <week1_local_ta_similarRange>±1.0</week1_local_ta_similarRange> 
# 2주차
# 3주차
# 4주차    

# 강수량 동일한 제공











