# strings.py
## 열거형 ##
# string tuple list
# in not in 연산 가능
# indexing 가능
# slicing 가능

# 문자열 #
name = "홍길동"
age = 20
print(name * 10)        # 곱셉은 문자열 반복
print(age ** 2)         # 제곱 400

print("이름: {} 나이: {}".format(name, age))
print("이름: {1} 나이: {0}".format(name, age))
print("이름: {age} 나이: {name}".format(name="김유신", age=30))

# 정렬
a = "Hello"
print("{0:10}".format(a))
print("{0:10s}".format(a))
print("{0:<10}".format(a))      # 왼쪽정렬
print("{0:>10}".format(a))      # 오른쪽정렬
print("{0:^10}".format(a))      # 가운데정렬

# 인덱싱
str = "Hello Python"
print(str)                      # 시작주소 ~ null 전까지
print(str[6])                   # P

# 슬라이싱
print(str[:])                   # Hello Python 시작:끝
print(str[0:15])                # Hello Python
# print(str[15])                # error
print(str[:4])                  # Hell      endindex -1
print(str[6:])                  # Python
print(str[6:12])                # Python
print(str[:-2])                 # Hello Pyth

# 문자열 함수 #
print(str.count("l"))           # 2
print(len(str))                 # 12
print(str.find("Py"))           # 6
print(str.index("Py"))          # 6
print(str.find("py"))           # -1
# print(str.index("py"))        # error
print(str.lower())              # hello python
print(str.upper())              # HELLO PYTHON
print(",".join(str))            # H,e,l,l,o, ,P,y,t,h,o,n

a = "       a     a      a        "
print(a)                        #        a     a      a
print(a.lstrip())               # a     a      a
print(a.rstrip())               #        a     a      a
print(a.strip())                # a     a      a

b = "A/B/C/D"
print(b.split("/"))             # ['A', 'B', 'C', 'D']        list

c = "123abc"
print(c.isnumeric())            # False
print(c.isdecimal())            # False
print(c.isdigit())              # False

print("0abc".isidentifier())    # False
print("a$bc".isidentifier())    # False
print("_abc_".isidentifier())   # True
print("가가".isidentifier())    # True
print("if".isidentifier())      # True 실제로는 불가능


