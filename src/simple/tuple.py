# tuple.py

# 수정 삽입 삭제 할 수 없다
m = [10, 20, 30]                  # List
w = (40, 50, 60)                  # Tuple
m[0] = 100; print(m)              # [100, 20, 30]
# w[0] = 400; print(w)            # error

z = (70, 80, 90)
print(w + z)                      # (40, 50, 60, 70, 80, 90)              합
print(w * 3)                      # (40, 50, 60, 40, 50, 60, 40, 50, 60)

# 인덱싱
zoo = ("dog", "cat", "lion", "tiger")
print(type(zoo))                  # <class 'tuple'>
zoo = zoo, "snake"
print(zoo)                        # (('dog', 'cat', 'lion', 'tiger'), 'snake')
# 0 ('dog', 'cat', 'lion', 'tiger')
# 1 'snake'
print(zoo[0])                     # ('dog', 'cat', 'lion', 'tiger')
print(zoo[0][1])                  # cat
print(zoo[1])                     # snake
print(zoo[1][1])                  # n
print(zoo[0][1][1])               # a

# 슬라이싱
print(zoo[0][1:3])                # ('cat', 'lion')
print(zoo[0][1][1:3])             # at

# 내장 함수
print(len(zoo[0]))                # 4
print(zoo[0].index("lion"))       # 2

# list와 tuple은 변환 가능
a = [1, 2, 3]
b = (4, 5, 6)
print(type(a))                    # <class 'list'>
print(type(b))                    # <class 'tuple'>
print(type(tuple(a)))             # <class 'tuple'>
print(type(list(b)))              # <class 'list'>

# 구조 분해 할당
# JavaScript            배열, JSON 가능
# Python                List, Tuple 가능
a, b, c = [10, 20, 30]
print(a, b, c)                    # 10 20 30
a, b, c = (1, 2, 3)
print(a, b, c)                    # 1 2 3
a, b, c = 4, 5, 6                 # () 생략 가능
print(a, b, c)                    # 4 5 6

d = (6, 4, 8, 2, 1)
# print (d.sort())                # error
print(sorted(d))                  # list [1, 2, 4, 6, 8]

