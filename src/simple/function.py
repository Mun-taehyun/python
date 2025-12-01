## 사용자 정의 함수 ##

#                     일반함수           오버로드          매개변수초기값            VarArgs
# Java                일반함수             가능                불가능              public void set(...m)       배열
# public int get() {
#   return a;
#}

# JavaScript       일반함수/멤버함수       불가능                가능              function set(구조분해할당)    배열, JSON
# function get() {
#   return a;
# }

# Python           일반함수/멤버함수       불가능                가능               def set(*m)                 Tuple
# def get():
# return a

# hello()                                 # error                 # Java          멤버함수는 가능
                                                                  # JavaScript    호이스팅으로 가능
def hello():                              # 선언 / 구현
  print("Hello Python!!")
hello()                                   # 호출
hello()

## 매개변수 ##
def max(a, b):
  if a > b:
    print(f"a: {a} 크다")
  elif a < b:
    print(f"b: {b} 크다")
  else:
    print("같다")
max(5, 2)
max(3, 7)
max(5, 5)
    
def min(a, b):
  if a > b:
    return b
  elif a < b:
    return a
  else:
    return "같다"

print(min(5 , 2))
print(min(3 , 4))
print(min(5 , 5))

# Tuple return
def calc(a, b):
  return (a + b, a - b, a * b, a / b)       # Tuple
hap, cha, gop, mok = calc(5, 2)
print(hap, cha, gop, mok)                   # 7 3 10 2.5

def calc1(a, b):
  return [a + b, a - b, a * b, a / b]       # List
hap, cha, gop, mok = calc(9, 3)
print(hap, cha, gop, mok)                   # 12 6 27 3.0

## 매개변수 초기값 ##
def calc(a, b, c):
  return a + b + c

# print(calc(2, 5))                         # error       오버로드 불가능
print(calc(2, 5, 7))                        # 14

def hap(a, b, c):
  return a + b + c
# print(hap(5, 2))                          # error        JavaScript 가능

# def cha(a=0, b, c):                       # 주기 시작했으면 뒤는 무조건 줘야한다
def cha(a, b=0, c=0):
  return a - b - c
print(cha(5, 2))                            # 3
# print(cha())                              # error

# VarArgs
def gop(a=1, b=1):
  return a * b
print(gop(5, 2))
# print(gop(5, 2, 3))                       # error
def hap(*args):
  sum = 0
  for data in args:
    sum += data
  return sum
print(hap(1, 2, 3, 4))                      # 10
print(hap(10, 20, 30))                      # 60

# def cha(*a, b):                           # error
# def cha(a, *b, *c):                       # error
def cha(a, *b):
  print(a, end="\t")
  sum = 0
  for data in b:
    sum -= data
  print(sum)
cha("A", 10, 20, 30, 40)                    # A       -100

## 키워드 인수 ##
def gop(a, b, c=1):
  return a * b * c
print(gop(5, 2))                            # 10
print(gop(5, 2, 3))                         # 30
print(gop(b=10, a=2))                       # 20
print(gop(5, 2, c=7))                       # 70
# print(gop(5, 2, a=10))                    # error
print(gop(5, c=7, b=2))                     # 70
print(gop(5, b=2))                          # 10
print(gop(a=5, b=2))                        # 10
# print(gop(a=5, c=2))                      # error
# print(gop(c=7, 5, 2))                     # error
print(gop(c=5, a=2, b=6))                   # 60

## 키워드 인수 사전 ##
def disp(a, *b, **c):                       # b - Tuple     c - Dictionary
  print(a, end="\t")
  for data in b:
    print(data, end=" ")
  print(end="\t")
  for key, value in c.items():
    print(f"{key}: {value}", end=" ")
  print()
disp("A", 10, 20, 30)                       # A       10 20 30
disp("B", 10, 20, aa=1, bb=2, cc=3)         # B       10 20   aa: 1 bb: 2 cc: 3
disp("C")                                   # C
disp(10, 20, 30, 40)                        # 10      20 30 40
disp("D", aa=1, bb=2, cc=3)                 # D               aa: 1 bb: 2 cc: 3
# disp(aa=1, bb=2, cc=3, "E")               # error
# disp(aa=1, bb=2)                          # error
# disp("F", aa=1, bb=2, 10, 20, 30)         # error
disp("G", (10, 20), {"aa": 1, "bb": 2})     # G       (10, 20) {'aa': 1, 'bb': 2}
disp("H", A=(10, 20), B={"aa": 1, "bb": 2}) # H               A: (10, 20) B: {'aa': 1, 'bb': 2}

def car(**option):
  print("<< 승용차 >>")
  if "name" in option: print("제조사: ", option["name"])
  if "color" in option: print("색상: ", option["color"])
  if "number" in option: print("인승: ", option["number"])
  if "cc" in option: print("배기량: ", option["cc"])

car(name="현대", cc="3000cc")
car(number="4", color="회색")

## 지역변수 / 전역변수 ##
a = 10
a = 100                                     # 재할당
print(a)                                    # 전역변수 100
def disp():
  global a                                  # 전역변수 최상단에 명시해야 한다
  print(a)                                  # 전역변수 100
  a = 20                                    # 전역변수 수정
  print(a)                                  # 전역변수 20
disp()                                      
print(a)                                    # 전역변수 20

b = 200
def disp():
  print(b)                                  # 전역변수 200

c = 10
def disp():
  c = 1000
  print(c)                                  # 지역변수 1000
disp()
print(c)                                    # 전역변수 10

