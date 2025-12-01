# for.py

# Java                for (int i; i < 10; i++)
#                     for (int a : 배열 or 컬렉션 or map)
#                     배열 or 컬렉션.forEach(람다함수)
#                     while ()
#                     do ~ while ()

# JavaScript          for (let i=0; i < 10; i++)
#                     for (let a in 배열)           a는 index
#                     for (let a of 배열)           a는 값
#                     for (let [key, value] of Object.entries(JSON 객체))
#                     배열.forEach((index, item, array) => {})       반복만
#                     배열.map((item, index) => {})                  새 배열을 리턴
#                     while ()
#                     do ~ while ()

# Python              for 변수 in List 또는 Tuple 또는 Set:
#                     for key, value in Dictionary.items():
#                     while 조건:

print(list(range(10)))                    # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(list(range(1, 10)))                 # [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(list(range(10, 1, -1)))             # [10, 9, 8, 7, 6, 5, 4, 3, 2]
print(list(range(1, 11, 2)))              # [1, 3, 5, 7, 9]

for i in range(1, 11):
  print(i, end=" ")                       # 1 2 3 4 5 6 7 8 9 10
print()
for i in range(10, 0, -1):
  print(i, end=" ")                       # 10 9 8 7 6 5 4 3 2 1
print()

## 나열형 ##
# List
a = [10, 20, 30, 40]
print(type(a))                            # <class 'list'>
for data in a:
  print(data, end=" ")                    # 10 20 30 40
print()

# Tuple
b = (1, 2, 3, 4)
print(type(b))                            # <class 'tuple'>
for data in b:
  print(data, end=" ")                    # 1 2 3 4
print()

# String
c = "ABCDE"
print(type(c))                            # <class 'str'>
for data in c:
  print(data, end=" ")                    # A B C D E
print()

# Set
d = {"가", "나", "다", "라"}
print(type(d))                            # <class 'set'>
for data in d:
  print(data, end=" ")                    # 가 라 나 다
print()

# Dictionary
e = {0: "a", 1: "B", 2: "C"}
print(type(e))                            # <class 'dict'>
for key, value in e.items():
  print(key, ":", value)                  # 0 : a   1 : B   2 : C

# List[(Tuple)]
f = [(1, 2), (3, 4), (5, 6)]
for aa, bb in f:
  print(aa, bb)                           # 1 2     3 4     5 6

# 리스트 축약 #
# for문으로 list 생성
g = [i for i in range(1, 11)]
print(g)                                  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

h = [i + 1 for i in range(10)]
print(h)                                  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 60점 이상이면 합격 아니면 불합격 출력
scores =  {'kim':89, 'lee':65, 'park':45, 'jung':96, 'choi':55, \
 'cho':50, 'hong':44, 'hwang':60, 'ki':87, 'sung':35}

for name, score in scores.items():
  if score >= 60:
    print(f"{name}: 합격")
  else:
    print(f"{name}: 불합격")
else:
  pass

# [print(f"{name}: 합격") if score >= 60 else print(f"{name}: 불합격") for name, score in scores.items()]

print()
## while ##
# do ~ while은 없다
for i in range(3):
  print(i, end=" ")
print("i: ", i)                           # Java - error / C - 3 / Python - 2

i = 0
while(i < 10):
  i += 1
  print(i, end=" ")                       # 1 2 3 4 5 6 7 8 9 10
else:
  print("끝")
print()

## break continue ##
i = 0
while True:
  i += 1
  if i == 11: break
  if i % 2 == 1: continue
  print(i, end=" ")                       # 2 4 6 8 10
print()

## enumerate() ##
s = {"홍길동", "김유신", "이순신"}
for i, data in enumerate(s, 100):
  print(f"{i}: {data}")                   # 100: 이순신     101: 홍길동     102: 김유신

m = {"a": "홍길동", "d": "이순신", "f": "김유신"}
for i, data in enumerate(m):
  print(f"{i}: {data}: {m[data]}")        # 0: a: 홍길동    1: d: 이순신    2: f: 김유신




