# inner_function.py

# Camel Case
# 첫글자 소문자. 두번째 단어의 첫글자는 대문자

# Snake Case
# 전체를 소문자. 단어 사이에 _을 사용한다.

# help()
# len()
# type()
# int() float() str()
# sorted()
# list() tuple()

# abs()
print(abs(-10))                               # 10
print(abs(10))                                # 10

# all() any()
# if 1:                                       # 참
# if 0:                                       # 거짓
# if "":                                      # 거짓
# if "A":                                     # 참
# if 100:                                     # 참
# if None:                                    # 거짓
# if "A" > "B":                               # 65 > 66 거짓
# if "" == 0:                                 # 거짓
# if 0 == None:                               # 거짓
# if 10 === "10":                             # error
if 10 == "10":                                # 거짓
  print("참")
else: 
  print("거짓")
print(all([1, 2, "A", True]))                 # True  전부 True냐
print(all([1, 2, "", 0]))                     # False
print(any([0, "", None, False, 1]))           # True  하나라도 True냐
print(any([0, "", None, False, 10 > 20]))     # False

# dir()
print(dir())                                  # 현재 모듈(현재 파일) ['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__']
a = 10
print(dir())                                  # ['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__', 'a']
def hap(a, b):
  return a + b
print(dir())                                  # ['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__', 'a', 'hap']

# class
# print(dir(str))
# print(dir(int))
# print(help(str))

# divmod()
print(divmod(7, 3))

# eval()
print("1 + 2")                                # 1 + 2
print(eval("1 + 2"))                          # 3

# id()
a = 10                                        # int 객체
print(id(a))                                  # 140737153889480       10진수    16진수 26     
print(id(10))                                 # 140737153889480
b = a
print(id(b))                                  # 140737153889480
# a, b 참조변수                                # Integer a = new Integer(10);
                                              # Integer b = a;      참조값

# min() max()
print(min("Python"))                          # P
print(max("Python"))                          # y

# pow()
print(pow(10, 2))                             # 100
print(10 ** 2)                                # 100

# zip
a = [1, 2, 3]
b = [4, 5, 6]
print(a + b)                                  # [1, 2, 3, 4, 5, 6]
print(list(zip(a, b)))                        # [(1, 4), (2, 5), (3, 6)]

# 람다함수 lambda
def add(a, b):
  return a + b
print(add(5, 2))                              # 7
# JavaScript                                  (a, b) => a + b;    (a, b) => {return a + b};
add = lambda a, b: a + b                      # lambda 매개변수, ...: return 값
print(add(3, 7))                              # 10

print((lambda a, b, c: a + b + c)(3, 5 , 7))  # 15

# filter(funtion, list)
def even(a):
  return a % 2 == 0                           # True False 리턴해야 한다
print(list(filter(even, range(10))))                  # [0, 2, 4, 6, 8]
print(list(filter(lambda a: a % 2 == 0, range(10))))  # [0, 2, 4, 6, 8]

# map(funtion, list)                          # List 전체를 가공한 새 List 생성
print(list(map(lambda a: a % 2 == 0, range(10))))     # [True, False, True, False, True, False, True, False, True, False]
print(list(map(lambda a: a % 4, range(10))))          # [0, 1, 2, 3, 0, 1, 2, 3, 0, 1]

# reduce(funtion, list)
# Hadoop 분석하는 알고리즘 MapReduce
# Java        import 패키지.패키지.클래스명
# JavaScript  import 변수, 함수, 클래스 from 패키지.파일명(모듈명) 단 export된 것만
# Python      from 파일명(모듈명) import 변수, 함수, 클래스

from functools import reduce
print(reduce(lambda a, b: a + b, range(10)))          # 45
# reduce 작업
# a 0   b 1   ->   a + b 1
# a 1   b 2   ->   a + b 3
# a 3   b 3   ->   a + b 6
# a 6   b 4   ->   a + b 10
# a 10  b 5   ->   a + b 15
# ...
# a 36  b 9   ->   a + b 45







