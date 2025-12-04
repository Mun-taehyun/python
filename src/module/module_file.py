# module_file.py
# 데이터        txt csv xml json rss database excel url log
## TXT ##

# f = open( "src/module/a.txt", "r", "utf-8" )          # error
# f = open( file="src/module/a.txt", mode="r", encoding="utf-8" )

# f = open( "src/module/a.txt", "r", encoding="utf-8" )   # 키워드 인수
# while True :
#     data = f.read()                             # f는 버퍼를 읽는 위치값(포인터)
#     if data == "" : break
#     print( data, end="" )
# print()

# # 이 위치에서는 f 가 끝까지 이동한 상태. f로 읽으면 못 읽는다
# # 또 읽으려면 f 값을 처음으로 되돌리거나 아니면 파일을 새로 연다
# f.seek( 0 )                                     # 처음으로 돌아가라

# w = open( "src/module/a_1.txt", "w", encoding="utf-8" )
# while True :
#     line = f.readline()                         # File Input. enter도 데이터
#     if not line :                          
#         break
#     print( line, end="" )                       # Console Output
#     w.write( line )                             # File Output
# print()
# f.close()

# # with ~ open 자동 close()
# with open( "src/module/b.txt", "r+", encoding="utf-8" ) as f :
#     for line in f :                             # enter도 데이터
#         print( line, end="" )
#         f.write( line )                         # b.txt 파일에 쓴다
#     print()

## CSV ##
# Comma Seperate Values

# datas = []
# with open( "src/module/c.csv", "r", newline="" ) as f :
#     for line in f :
#         datas.append( line )
#         for data in line.split(",") :
#             print( data, end="\t" )
# with open( "src/module/c_1.txt", "w" ) as f :
#     # print( datas )    
#     for data in datas :
#         for d in data.split( "," ) :
#             f.write( "{0:>20s}".format( d ) )
    

# 피클링
# 서로 다른 자료형을 한 번에 관리 -> 파일
# C             구조체          구조체 단위 입출력
# Java          클래스          객체 단위 입출력
# Python        클래스          피클링

import pickle
class User :
    def __init__( self, name="noname", age=0, tel="0000-0000" ) :
        self.name = name
        self.age = age
        self.tel = tel
    def get_name( self ) :
        return self.name
    def get_age( self ) :
        return self.age
    def get_tel( self ) :
        return self.tel

hong = User( "홍길동", 30, "1111-2222" )

with open( "src/module/user.txt", "wb" ) as f :         # 바이너리로 저장 필수
    pickle.dump( hong, f )
with open( "src/module/user.txt", "rb" ) as f :
    user = pickle.load( f )
    print( "이름 :", user.get_name() )
    print( "나이 :", user.get_age() )
    print( "전화번호 :", user.get_tel() )

users = [
    User( "김유신", 20, "2222-3333" ),
    User( "이순신", 30, "3333-1111" ),
    User( "강감찬", 25, "3333-2222" )
]
with open( "src/module/users.txt", "wb" ) as f :
    pickle.dump( users, f )
with open( "src/module/users.txt", "rb" ) as f :
    us = pickle.load( f )
    for u in us :
        print( u.get_name(), "\t", u.get_age(), "\t" ,u.get_tel() )
    print()



