# inheritance.py

## 상속 ##

# class Animal:
#   name = "Animal"
#   age = 10
#   def get_name(self):
#     return self.name
#   def get_age(self):
#     return self.age

# class Dog(Animal):
#   name = "Dog"

# animal = Animal()
# print("이름:", animal.get_name())                       # 이름: Animal
# print("나이:", animal.get_age())                        # 나이: 10

# dog=Dog()
# print("이름:", dog.get_name())                          # error           이름: Dog
# print("나이:", dog.get_age())                           # error           나이: 10

# 생성자 호출
class Animal:
  __name = "동물"
  def __init__(self, name=""):
    self.__name = name
    print("부모 생성자")
  def get_name(self):
    return self.__name
class Dog(Animal):
  def __init__(self, name=""):
    print("Dog 생성자")
    # self.__name = name                              # Dog 클래스에 non_static 변수 생성한다.
    Animal.__init__(self, name)                       # 부모 생성자 호출
class Cat(Animal):
  def __init__(self, name=""):
    print("Cat 생성자")
    # super().__init__(name)
class Fish(Animal):                                   # 디폴트 생성자 실행.
  None
class Spider(Animal):
  age = 10
  def get_age(self):
    return self.age
class Snake(Animal):
  def __init__(self, name, size):
    super().__init__(name)
    self.size = size
    print("Snake 생성자")
  def get_size(self):
    return self.size
  
dog = Dog("누렁이")                                   # Dog 생성자 부모 생성자(직접 호출)
print("이름:", dog.get_name())                        # 이름: 누렁이

cat = Cat("나비")                                     # 명시해서 호출하지 않으면 부모생성자가 호출되지 않는다.
print("이름:", cat.get_name())                        # 이름: 동물

fish = Fish("알풀")                                   # Default 생성자 -> 부모 생성자
print("이름:", fish.get_name())                       # 이름: 호출

# spider = Spider("구트", 10)                         # Animal.__init__() 생성자 에러
# print("이름:", spider.get_name())
# print("나이:", spider.get_age())

snake = Snake("불파이톤", 200)                        # 부모 생성자(직접호출) -> Snake 생성자
print("이름:", snake.get_name())                      # 이름: 볼파이톤
print("크기:", snake.get_size())                      # 크기: 200

print()
## 다중상속 ##
# C++               다중상속 가능. 사용 불가능
# Jaava             다중상속 불가능. 인터페이스로 사용 가능
# Python            다중상속 가능. 사용 가능

class Fruits:
  def __init__(self, name="noname"):
    self.name = name                                  # non-static 멤버변수
    print("Fruits 생성자")
  def get_name(self):
    return self.name

class Plant:
  def __init__(self, kind=""):
    self.kind = kind                                  # non-static 멤버변수
    print("Plant 생성자")
  def get_kind(self):
    return self.kind

class Apple(Fruits, Plant):                           # 다중상속 가능
  def __init__(self, name="안동", color="red", kind=""):
    # 호출하지 않으면 부모 클래스 생성자 호출 안됨 -> name 변수가 생성되지 않는다.
    super().__init__(name)
    # 호출하지 않으면 부모 클래스 생성자 호출 안됨 -> kind 변수가 생성되지 않는다.
    Plant.__init__(self, kind)
    self.color = color
    print("Apple 생성자")
  def get_color(self):
    return self.color
  
class CrapApple(Apple):                               # 꽃사과
  def __init__(self, name="", color="", kind="", size=0):
    super().__init__(name, color, kind)               # 호출하지 않으면 변수가 생성되지 않는다
    self.size = size
    print("CrapApple 생성자")
  def get_size(self):
    return self.size
  
apple = Apple("안동", "빨간색", "부사")
print("색상:", apple.get_color())                     # 색상: 빨간색
print("이름:", apple.get_name())                      # 이름: 안동
print("품종:", apple.get_kind())                      # 품종: 부사
print()

crap = CrapApple("크랩", "초록색", "꽃사과", 5)
print("색상:", crap.get_color())                      # 색상: 초록색
print("이름:", crap.get_name())                       # 이름: 크랩
print("품종:", crap.get_kind())                       # 품종: 꽃사과
print("크기:", crap.get_size())                       # 크기: 5
# Java              상속 받으면 super() 부모생성자 자동 호출 - 에러 발생
# Python            super()가 없어서 부모생성자가 자동 호출. 단 default 생성자를 제외하고

## 오버라이드 ##
class Orange(Fruits, Plant):
  def __init__(self, name="noname", kind=""):
    super().__init__(name)
    Plant.__init__(self, kind)
    print("Orange 생성자")
  def get_name(self):
    return "Orange " + self.name
  def get_kind(self):
    return "Orange " + self.kind

print("\n 오버라이드")
# 오버라이드 하기 전
orange = Orange("캘리포니아", "썬키스트")               # Fruits 생성자 -> Plant 생성자 -> Orange 생성자
# print("이름:", orange.get_name())                      # 이름: 캘리포니아
# print("품종:", orange.get_kind())                      # 품종: 썬키스트

# 오버라이드 후
print("이름:", orange.get_name())                      # 이름: Orange 캘리포니아
print("품종:", orange.get_kind())                      # 품종: Orange 썬키스트

### 다형성 ###
## 추상클래스 ##
# 추상메서드 #
# from abc import abstractmethod
# class Bread:
#   def __init__(self, name="", **kwargs):
#     self.name = name
#     print("Bread 생성자")
#     super().__init__(**kwargs)
#   def get_name(self):
#     return self.name
#   def disp(self):                                     # 추상 메서드
#     print("Bread:", self.name)

# class Toast(Bread):
#   None                                                # 부모클래스 생성자 호출

# class Cake(Bread):
#   def disp(self):                                     # 오버라이드
#     print("Cake:", self.name)

# class RedBean(Bread):
#   def disp(self):                                     # 오버라이드
#     print("RedBean:", self.name)

# print("\n추상클래스 / 추상메서드")
# toast = Toast("토스트")                               # Bread 생성자
# cake = Cake("케이크")                                 # Bread 생성자
# redBean = RedBean("단팥빵")                           # Bread 생성자
# toast.disp()                                          # Bread: 토스트
# cake.disp()                                           # Cake: 케이크
# redBean.disp()                                        # RedBean: 단팥빵

# 추상 메서드 #
# from abc import abstractmethod
# # 추상메서드를 갖는 클래스는 자동으로 추상클래스가 된다   X
# class Bread:                                          
#   def __init__(self, name="", **kwargs):
#     self.name = name
#     print("Bread 생성자")
#     super().__init__(**kwargs)
#   def get_name(self):
#     return self.name
#   @abstractmethod
#   # 구현할 수 없다                                     X
#   # 자식클래스는 반드시 재정의 해야한다                  X
#   def disp(self):                                     # 추상 메서드
#     print("Bread:", self.name)

# class Toast(Bread):
#   None                                                # 재정의를 하지 않았다

# class Cake(Bread):
#   def disp(self):                                     # 오버라이드
#     print("Cake:", self.name)

# class RedBean(Bread):
#   def disp(self):                                     # 오버라이드
#     print("RedBean:", self.name)

# print("\n추상클래스 / 추상메서드")
# toast = Toast("토스트")                               # Bread 생성자
# cake = Cake("케이크")                                 # Bread 생성자
# redBean = RedBean("단팥빵")                           # Bread 생성자
# toast.disp()                                          # Bread: 토스트
# cake.disp()                                           # Cake: 케이크
# redBean.disp()                                        # RedBean: 단팥빵

## 추상 클래스 ##
# from abc import abstractmethod, ABCMeta
# # 추상메서드를 갖는 클래스는 자동으로 추상클래스가 된다   X
# class Bread(metaclass=ABCMeta):                       # 추상클래스          틀/규칙을 정한디
#   def __init__(self, name="", **kwargs):
#     self.name = name
#     print("Bread 생성자")
#     super().__init__(**kwargs)
#   def get_name(self):
#     return self.name
#   @abstractmethod
#   # 구현할 수 없다                                     X
#   # 자식클래스는 반드시 재정의 해야한다                  O
#   def disp(self):                                     # 추상 메서드. 구현해도 된다.
#     # print("Bread:", self.name)                      # 구현할 필요가 없다
#     pass

# class Toast(Bread):                                   # 추상클래스를 상속받았을 경우 추상메서드는 반드시 구현
#   def disp(self):
#     print("Toast:", self.name)

# class Cake(Bread):
#   def disp(self):                                     # 오버라이드
#     print("Cake:", self.name)

# class RedBean(Bread):
#   def disp(self):                                     # 오버라이드
#     print("RedBean:", self.name)

# print("\n추상클래스 / 추상메서드")
# toast = Toast("토스트")                               # Bread 생성자
# cake = Cake("케이크")                                 # Bread 생성자
# redBean = RedBean("단팥빵")                           # Bread 생성자
# toast.disp()                                          # Toast: 토스트
# cake.disp()                                           # Cake: 케이크
# redBean.disp()                                        # RedBean: 단팥빵

## 다형성 ##
# from abc import abstractmethod, ABCMeta
# # 추상메서드를 갖는 클래스는 자동으로 추상클래스가 된다   X
# class Bread(metaclass=ABCMeta):                       # 추상클래스          틀/규칙을 정한디
#   def __init__(self, name="", **kwargs):
#     self.name = name
#     print("Bread 생성자")
#     super().__init__(**kwargs)
#   def get_name(self):
#     return self.name
#   @abstractmethod
#   # 구현할 수 없다                                     X
#   # 자식클래스는 반드시 재정의 해야한다                  O
#   def disp(self):                                     # 추상 메서드. 구현해도 된다.
#     # print("Bread:", self.name)                      # 구현할 필요가 없다
#     pass
#   @classmethod                                        # 객체를 대신 생성만 한다.
#   def get_class(cls, name):
#     return cls(name)

# class Toast(Bread):                                   # 추상클래스를 상속받았을 경우 추상메서드는 반드시 구현
#   def disp(self):
#     print("Toast:", self.name)

# class Cake(Bread):
#   def disp(self):                                     # 오버라이드
#     print("Cake:", self.name)

# class RedBean(Bread):
#   def disp(self):                                     # 오버라이드
#     print("RedBean:", self.name)

# print("\n추상클래스 / 추상메서드")
# # toast = Toast("토스트")                               # Bread 생성자
# # cake = Cake("케이크")                                 # Bread 생성자
# # redBean = RedBean("단팥빵")                           # Bread 생성자
# # toast.disp()                                          # Toast: 토스트
# # cake.disp()                                           # Cake: 케이크
# # redBean.disp()                                        # RedBean: 단팥빵

# # 클래스메서드로 객체 생성
# # b = Bread.get_class("클래스메서드 빵")                 # 객체를 생성할 수 없다
# t = Toast.get_class("클래스메서드 토스트")               # cls <- Toast         토스트객체 생성
# c = Cake.get_class("클래스메서드 케이크")                # cls <- Cake          케이크객체 생성
# r = RedBean.get_class("클래스메서드 단팥빵")             # cls <- RedBean       단팥빵객체 생성

# t.disp()                                                # Toast: 클래스메서드 토스트
# c.disp()                                                # Cake: 클래스메서드 케이크
# r.disp()                                                # RedBean: 클래스메서드 단팥빵
# print("Toast:", t.get_name())
# print("Cake:", c.get_name())
# print("RedBean", r.get_name())

## Python의 다형성 ##
# C++               부모가 자식 메서드 호출 불가능 - 단 자식 메서드의 주소(포인터)를 넘기면 가능
# Java              부모가 자식 메서드 호출 불가능
# Python            부모가 자식 메서드 호출 가능

# 자식클래스를 나열한 컬렉션을 반복문을 돌린다
# 추상메서드일 경우 자식클래스에 동일한 메서드가 존재한다는 확신이 생긴다               X
# 추상클래스는 반드시 재정의해야 한다.                                               O
# 자식클래스를 추가할 때 기존 클래스를 수정할 필요없다                                 O 
# 부모클래스의 메서드를 호출하면서 자식 클래스 메서드를 선택해서 실행할 수 있다          O
class Bread():                       
  def __init__(self, name="", **kwargs):
    self.name = name
    print("Bread 생성자")
    super().__init__(**kwargs)
  def disp_bread(self):
    return self.disp()                              
class Toast(Bread):                                   
  def disp(self):
    print("Toast:", self.name)

class Cake(Bread):
  def disp(self):                                   
    print("Cake:", self.name)

class RedBean(Bread):
  def disp(self):                                     
    print("RedBean:", self.name)

print("\n추상메서드 / 추상클래스")
t = Toast("토스트")
c = Cake("케이크")
r = RedBean("단팥빵")
t.disp_bread()
c.disp_bread()
r.disp_bread()
