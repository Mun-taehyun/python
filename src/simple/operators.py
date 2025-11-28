# operators.py

# 증감연산자 #
a = 10
a = a + 10
a += 10
# a++                   # error
print(a)                # 30

# 제곱
print(a**2)             # 900
print("ABC"*2)          # ABCABC

# 산술연산자 #
print(5 / 2)            # 2.5
print(5 // 2)           # 2
print(5.0 // 2)         # 2.0
print(5 % 2)            # 1

# 비트 논리연산자 #
print(20 & 12)          # 4
print(20 | 12)          # 28
print(20 ^ 12)          # 24

# 논리 연산자 #
print(False and False)  # False
print(False and True)   # False
print(True and False)   # False
print(True and True)    # True

print(False or False)  # False
print(False or True)   # True
print(True or False)   # True
print(True or True)    # True

# in  not in
# 열거형은 모두 가능. string tuple list
print("P" in "Hello Python!!")      # True
print("p" in "Hello Python!!")      # False
print("p" not in "Hello Python!!")  # True

# is 문자열 비교
# Java                                Python
# "ABC" == "ABC"        주소비교        is
# "ABC".equals("ABC")   내용비교        ==

a = "Hello"             # 객체 메모리 할당
b = "Hello"             # 객체 메모리 할당
print(a == b)           # 내용비교 True
print(a is b)           # 주소비교 True
a += "Python"
b += "Python"
print(a == b)           # 내용비교 True
print(a is b)           # 주소비교 False
print(a != b)           # 내용비교 False
print(a is not b)       # 주소비교 True

# 산술 대입 연산자 #
c = 10
c += 10; print(c)       # 20
c -= 10; print(c)       # 10
c *= 10; print(c)       # 100
c /= 10; print(c)       # 10.0          / 실수연산  // 정수연산
c //= 10; print(c)      # 1.0
c %= 10; print(c)       # 1.0

# 쉬프트 대입 연산자
d = 20
d <<= 2; print(d)       # 80
d >>= 2; print(d)       # 20

# 비트 논리 대입 연산자 #
e = 10
e &= 10; print(e)       # 10
e != 10; print(e)       # 10
e ^= 10; print(e)       # 0


