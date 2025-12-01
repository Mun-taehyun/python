# class.py
# 캡슐화 상속
# 다형성은 성립이 안된다

# Java                    public class Test {생성자, this, 멤버}
#                         OOP 객체지향 프로그래밍
# JavaScript              function Test(생성자) {this, 멤버}
#                         class Test() {constructor(super(), this, 멤버)}
# Python                  class Test: __init__(생성자), __del__(소멸자), self, 멤버
#                         MOP 모듈지향 프로그래밍

## 캡슐화 ##
# __변수                   외부에서 접근 불가능

# _a = 10
# __a = 20
# print("_a:", _a)              # 일반변수
# print("__a:", __a)            # 일반변수
# def get_a():                  # 일반함수
#   return _a
# print(get_a())
# def get__a():                 # 일반함수
#   return __a
# print(get__a())

# # 클래스(설계도)
# class User:
#   _name = "홍길동"
#   __age = 30
#   tel = "1111-2222"
#   def set(self, _name, __age, tel):
#     self._name = _name
#     self.__age = __age
#     self.tel = tel
#   def get_name(self):
#     return self._name
#   def get__age(self):
#     return self.__age
#   def get_tel(self):
#     return self.tel
  
# # 객체생성. 메모리 할당
# user = User()                         # 변수(참조변수) = 인스턴스
# print("이름: ", user._name)           # 이름: 홍길동
# # print("나이: ", user.__age)         # private 역할. 외부 접근 불가능
# print("나이: ", user._User__age)      # 나이: 30        완벽한 캡슐화는 불가능.
# print("전화번호: ", user.tel)          # 전화번호: 1111-2222

# print("이름: ", user.get_name())       # 이름:  홍길동
# print("나이: ", user.get__age())       # 나이:  30
# print("전화번호: ", user.get_tel())    # 전화번호:  1111-2222

# user.set("김유신", 40, "2222-3333")

# print("이름: ", user.get_name())       # 이름: 김유신
# print("나이: ", user.get__age())       # 나이: 40
# print("전화번호: ", user.get_tel())    # 전화번호: 2222-3333

# print(dir(User))
# # ['_User__age', __init__', '_name', 'get__age', 'get_name', 'get_tel', 'set', 'tel']

## 생성자 / 소멸자 ##
# __init__ 생성자     객체 초기화. 생성자 오버로드 불가능
#                     기본생성자는 있다.
# __del__  소멸자     메모리 정리. 소멸자 오버로드 불가능. PVM 자동으로 메모리 반납

# class Person:
#   # name = "홍길동"                              # 생성자로 처리
#   # age = 30                                    # 생성자로 처리
#   # 기본 생성자를 구현할 수 없다. 오버로드 불가능
#   def __init__(self, name="noname", age=0):     # 자동으로 멤버변수 생성. 객체 초기화
#     self.name = name
#     self.age = age
#     print(self.name, ": 생성자")
#   def get(self):
#     return self.name, self.age                  # Tuple return
#   def __del__(self):
#     print(self.name, ": 소멸자")

# print(dir(Person))    #['__init__', '__del__', 'get']  # name age가 명시되지 않는다
# kim = Person("홍길동", 30)                      # 생성자 호출
# print(kim.get())                                # ("홍길동", 30)

# lee = Person("이순신", 20)                      # 생성자 호출
# print(lee.get())                                # ("이순신", 30)
# del lee                                         # 이순신 소멸자 호출
# # 홍길동 소멸자 호출

## static ##
# 모든 객체가 공유                  O
# 메모리 영역중 static 영역에 할당   X
# 메모리가 하나만 할당된다           X
# 먼저 할당된다                     X
# 인터프리터 언어라서 명시           X
# 사용할 때 static으로 사용
# non-static          객체 멤버 멤버
# static              클래스명 멤버 멤버

# static 변수 #

# class Member:
#   name = "홍길동"                           # static 변수
#   count = 0                                # static 변수 
#   def __init__(self, age=0, cnt=0):
#     self.age = age                         # non-static 변수
#     self.cnt = cnt                         # non-static 변수
#     Member.count += 1                      # 클래스명.멤버
#     self.cnt += 1                          # 객체.멤버(self.멤버)
#   @classmethod
#   def get_count(cls):
#     return cls.count                       # count로 명시하면 에러
#   def get_cnt(self):
#     return self.cnt

# print(Member.name)
# print(Member.count)
# # print(Member.age)                        # error
# # print(Member.cnt)                        # error

# kim = Member(20)
# print("이름:", kim.name)
# print("static:", kim.count)
# print("나이:", kim.age)
# print("non-static:", kim.cnt)

# lee = Member(20)
# print("이름:", lee.name)
# print("static:", lee.count)
# print("나이:", lee.age)
# print("non-static:", lee.cnt)

# static 함수 #
# class Car:
#   name = "sonata"                           # static 변수
#   def __init__(self, name, cc="1000cc"):
#     self.cc = cc
#     self.name = name                        # non-static 변수. static name과는 다른 변수
#   def get_name(self):
#     return self.name
#   def get_cc(self):
#     return self.cc
#   def get_static_name(self):                # non-static self가 필수
#     return Car.name
#   @staticmethod                             # 없어도 동작하지만 명시하도록 한다.
#   def get_static_func():                    # static 함수. self 필요 없다.
#     return Car.name

  
# kia = Car("pride", "2000cc")
# print("이름:" , kia.get_name())             # 이름: pride
# print("배기량:", kia.get_cc())              # 배기량: 2000cc

# print("이름 static:", Car.name)             # 이름 static: sonata
# print("이름:", kia.get_static_name())       # 이름: sonata
# print("이름:", Car.get_static_func())       # 이름: sonata        static 함수 호출

# # 클래스 메서드 #
# class Pet:
#   def __init__(self, __name="dog", __color="white"):
#     self.__name = __name
#     self.__color = __color
#   def get_name(self):
#     return self.__name
#   def get_color(self):
#     return self.__color
#   @classmethod
#   def get_class(cls):                         # 매개변수로 클래스를 전달한다
#     return cls()                              # 생성자 호출
  
# pet = Pet.get_class()
# print("종류:", pet.get_name())                # 종류: dog
# print("색상:", pet.get_color())               # 색상: white

# # print("종류:", pet.__name)                  # error
# # print("색상:", pet.__color)                 # error

class Pet:
  def __init__(self, __name="dog", __color="white"):
    self.__name = __name
    self.__color = __color
  @property
  def get_name(self):
    return self.__name
  @property
  def get_color(self):
    return self.__color
  @classmethod
  def get_class(cls):                         # 매개변수로 클래스를 전달한다
    return cls()                              # 생성자 호출
  
pet = Pet.get_class()
# print("종류:", pet.get_name())                # error
# print("색상:", pet.get_color())               # error

print("종류:", pet.get_name)                # 종류: dog
print("색상:", pet.get_color)               # 색상: white

pet1 = Pet.get_class()
pet2 = Pet.get_class()
print(id(pet1), id(pet2))