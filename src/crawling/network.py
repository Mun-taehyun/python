# src/crawling/network.py
import urllib.request as req
import urllib.error as err

# try :
#     resp = req.urlopen( "http://www.daum.net" )
#     data = resp.read( 100 )     
#     print( data )                             # HTML CSS JavaScript 문자열로
# except err.URLError as e :
#     print( e.reason )                         # [Errno 11001] getaddrinfo failed
#     print( "URL을 확인하세요" )                 # b'<!doctype html>\n<html lang="ko">\n <head>\n  <meta charset="utf-8">\n  <title>Daum</title>\n  <meta http'


# resp = req.urlopen( "http://daum.net" )
# print( resp )                                 # <http.client.HTTPResponse object at 0x0000022E517DAB60>
# print( "URL :", resp.geturl() )               # URL : https://www.daum.net/

# headers = resp.info()
# print( type( headers ) )                      # <class 'http.client.HTTPMessage'>
# print( headers )
# print( "date :", headers["date"] )
# print( "len :", len( resp.read() ) )          # len : 631131


url = "http://www.google.com/robots.txt"        # text
resp = req.urlopen( url )
datas = resp.read()
print( datas )

url = "https://jsonplaceholder.typicode.com/posts/1"        # json
resp = req.urlopen( url )
datas = resp.read()
print( datas )

from bs4 import BeautifulSoup as bs












