# if.py

# if:
# if:   else:
# if:   elif:   else:
# switch ~ case는 없다

# 명령중 인수 / 명령행 매개변수
# Java          java if 10 20 30
#               main(String args[])       args[0] 10   args[1] 20   args[2] 30
# Python        python if.py 10 20 30
#               import sys                sys.argv[1] 10  sys.argv[2] 20  sys.argv[3] 30

# 콘솔 입출력99
# a = input("정수: ")
# b = input("정수: ")
# print(a + b)                  # 1020
# print(int(a) + int(b))        # 30

# a = eval(input("정수: "))
# b = eval(input("정수: "))
# print(a + b)                  # 30

score = eval(input("점수: "))
if score >=0 and score <= 100:
  if score >= 90:
    print("A학점")
  elif score >= 80:
    print("B학점")
  elif score >= 70:
    print("C학점")
  elif score >= 60:
    print("D학점")
  else:
    print("F학점")
else:
  pass
  # print("잘못입력")

