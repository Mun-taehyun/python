# variable.py

# 자료형 #
print(type(10))       # <class 'int'>
print(type(10.5))     # <class 'float'>
print(type('10'))     # <class 'str'>
print(type("10"))     # <class 'str'>
print(type(10 + 10j)) # <class 'complex'>
print(type(12345678901234567891234567123))    # <class 'int'>
print(type(5 / 2))    # <class 'float'>
print(type(10 + 10))  # <class 'int'>

# 교환 #
a = 10
b = 20
a, b = b, a
print(a, b)           # 20 10

# 삭제 #
del a, b
#print(a, b)          # error

# \
a = "우리나라 \
        대한민국"
print(a)

b = """우리나라
       대한민국"""
print(b)

# 형변환 #
print(type(int(10.5)))     # <class 'float'>
print(type(float(10)))     # <class 'int'>
#print(type(int('ABC')))   # error
print(type(int("123")))    # <class 'int'>
print(type(str(123)))      # <class 'str'>


# 출력 #
print('ABC', 'DEF')        # ABC DEF
print('ABC' 'DEF')         # ABCDEF
print('ABC'+'DEF')         # ABCDEF
print("{0} {1}".format("ABC", "DEF")) # ABC DEF
print("{} {}".format("ABC", "DEF")) # ABC DEF

# 변환문자              d 10진수 f 실수 s 문자열
print("{0:10s} {1:10s}".format("ABC", "DEF"))
print("{0:.2f}".format(1234.5678))          # 1234.57
print("ABC", "\t", "DEF")   # ABC      DEF


