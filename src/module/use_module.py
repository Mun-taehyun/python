# src\module\use_module.py
# import 패키지.모듈명
import lib.my_module
print("모듈명:", lib.my_module.__module_name__)
print("이름:", lib.my_module.name)
lib.my_module.hello()
lib.my_module.bye()
kim = lib.my_module.User("이순신", 20, "2222-3333")
print("이름:", kim.get_name())
print("나이:", kim.get_age())
print("전화번호:", kim.get_tel())

print()
# import 모듈명 as 모듈별칭
import lib.my_module as my
print("이름:", my.name)
print("모듈명:", my.__module_name__)
my.hello()
my.bye()
lee = my.User("이순신", 30, "3333-1111")
print("이름:", lee.get_name())
print("나이:", lee.get_age())
print("전화번호:", lee.get_tel())

# from lib.모듈명 import 변수, 함수, 클래스
from lib.my_module import name, hello as h, bye as b, User as U
print("이름:", name)
# print("모듈명:", my.__module_name__)        # error
# hello()                                     # error
# bye()                                       # error
h()
b()
# hong = User("홍길동", 25, "3333-2222")      # error
hong = U("홍길동", 25, "3333-2222")
print("이름:", hong.get_name())
print("나이:", hong.get_age())
print("전화번호:", hong.get_tel())
print()

# from 패키지.모듈명 import *                   # __로 시작하는 변수 제외
from lib.my_module import *
print("이름:", name)
# print("모듈명:", my.__module_name__)          # error
hello()                                     
bye()                                       

kang = User("강감찬", 35, "3333-3333")      
print("이름:", kang.get_name())
print("나이:", kang.get_age())
print("전화번호:", kang.get_tel())


