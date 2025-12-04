# module_std.py
# 기본 모듈들

import sys
# print(dir(sys))
print(sys.version_info)             # sys.version_info(major=3, minor=13, micro=9, releaselevel='final', serial=0)
print(sys.stdin)                    # <_io.TextIOWrapper name='<stdin>' mode='r' encoding='utf-8'>
print(sys.stdout)                   # <_io.TextIOWrapper name='<stdout>' mode='w' encoding='utf-8'>
# print(dir())                      # sys
print(__name__)                     # 현재 모듈 __main__
print(__file__)                     # 현재 모듈 module_std.py
print(__package__)                  # 현재 모듈 None

import os
path = "C:\\"
if not os.path.exists(os.path.join(path, "test")):
  print("폴더 생성:", os.mkdir(os.path.join(path, "test")))
for file in sorted(os.listdir(path)):       # 파일 = 폴더, 파일
  if os.path.isdir(path + file):
    print("폴더:", file, end="\t\t\t")
  else:
    print(f"파일: {file}({os.path.getsize(path + file)})", end="\t\t\t")
  print(path + file)
print("절대 경로:", os.path.abspath(os.path.join(path, "test")))
if os.path.exists(os.path.join(path, "test")):
  print("폴더 삭제:", os.rmdir(os.path.join(path, "test")))
print("폴더 확인:", os.path.exists(os.path.join(path, "test")))

## logging ##
# import logging, os
# import platform
# print( platform.platform() )            # Windows-10-10.0.19045-SP0
# if platform.platform().startswith( "Windows" ) :
#     # Windows 의 경우
#     logfile = os.path.join( os.getenv( "HOMEDRIVE" ), os.getenv( "HOMEPATH" ), "test.log" )
# else :
#     # 다른 운영체제의 경우
#     logfile = os.path.join( os.getenv( "HOME" ), "test.log" )
# print( logfile )                        # C:\Users\kosmo\test.log
# logging.basicConfig(
#     level=logging.DEBUG,
#     format="[Test] %(asctime)s : %(levelname)s : %(message)s",
#     filename=logfile,
#     filemode="a"
# )
# logging.critical( "critical" )
# logging.error( "error" )
# logging.warning( "warning" )
# logging.info( "info" )
# logging.debug( "debug" )


## datetime ##
# from datetime import date, time, datetime, timedelta
# now = date.today()
# print( now )                            # 2025-12-02
# print( str( now.year ) + "년 " + str( now.month ) + "월 " + str( now.day ) + "일 " )
# now = datetime.today()
# print( now )                            # 2025-12-02 10:41:37.543104
# print( str( now.hour ) + "시 " + str( now.minute ) + "분 " + str( now.second ) + "초 " )
# print( time )

# # print( now + 30 )                     # error datetime 객체 + int
# print( now + timedelta( 30 ) )          # 2026-01-01 10:47:46.387748

# # 날짜를 문자로
# print( now.strftime( "%y년 %m월 %d일 %H:%M:%S" ) )      # 25년 12월 02일 10:51:31
# print( now.strftime( "%Y년 %m월 %d일 %H:%M:%S" ) )      # 2025년 12월 02일 10:51:54

# # 문자를 날짜로 
# # [Test] 2025-12-02 10:19:46,943 : DEBUG : debug       # log
# str = "2025-12-02 10:19:46,943"
# t = datetime.strptime( str, "%Y-%m-%d %H:%M:%S,%f" )
# print( type( t ) )
# print( t.year )
# print( t.month )
# print( t.day )
# print( t.hour )
# print( t.minute )
# print( t.second )
# print( t.microsecond )
# print( help( timedelta ) )



## random ##
import random
# random.seed( 1 )                                              # 동일한 랜덤 발생
for i in range( 6 ) :
    # print( random.random(), end="\t" )                        # 0.0 <= float < 1.0
    # print( int( random.random() * 100 ) + 1, end="\t" )       # 1 ~ 100    
    # print( random.randint( 1, 46 ), end="\t" )                # 1 ~ 45
    # print( random.uniform( 1, 46 ), end="\t" )                # a ~ b 까지 실수 난수
    # print( random.gauss( 10, 5 ) )                            # 평균, 표준편차(퍼진 정도)
    print( random.randrange( 0, 46, 3 ), end="\t" )             # 3의 배수. 시작, 끝, 증가값 

print()
m = [ 10, 30, 70, 40, 50, 60, 80, 90]
print( random.sample( m, 5 ) )                                  # 범위 내에서 중복제거 
print( m )  
random.shuffle( m )
print( m )
print( random.choice( m ) )
print( random.choices( m, k=5 ) )                               # 중복 허용