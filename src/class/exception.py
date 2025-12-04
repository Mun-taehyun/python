## 예외 처리 ##

# 예외
#                   에러                      경고                      예외
# C                 O                         O                         X
# Java              Error                     Error                     Exception
# Python            Syntex Error              Syntex Error              Semantic Error

# try:
# except:
#else:
#finally

# try:
#   a = eval(input("정수: "))               # 예외가 발생하면 except 실행
#   print("결과:", 100 / a)                 # 예외가 없을 때 실행
# except NameError:
#   print("숫자만 입력하세요")

# import traceback
# try:
#   a = eval(input("정수: "))                 # 예외가 발생하면 except 실행
#   print("결과:", 100 / a)                   # 예외가 없을 때 실행
# except NameError:
#   print("숫자만 입력하세요")
# except ZeroDivisionError:
#   print("0으로 나누면 안됩니다")
# except:
#   traceback.print_exc()
# else:
#   print("정상적으로 계산되었음")
# finally:
#   print("프로그램 끝")

## 사용자 정의 예외 ##
# Java                  throw
# Python                raise
class GuGuException(Exception):
  def __init__(self, msg):
    print(msg)
class NumberException(Exception):
  pass
try:
  dan = eval(input("구구단: "))
  if dan < 2 or dan > 9:
    raise GuGuException("2~9사이만 입력해 주세요")
  # if dan.is_integer:
  #   raise NumberException() 
except GuGuException:
  pass
except NumberException:
  print("정수만 입력하세요")
except NameError:
  print("숫자만 입력하세요")
else:
  for i in range(1, 10):
    print(dan, "*", i, "=", dan * i)



