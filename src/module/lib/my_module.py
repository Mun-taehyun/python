# src\module\lib\my_module.py

__version__ = 1.0
__module_name__ = "My"

name = "홍길동"
def hello():
  print(name + "님 안녕하세요")
def bye():
  print(name + "님 안녕하계세요")

class User:
  def __init__(self, name="noname", age=0, tel="0000-0000"): 
    self.name = name
    self.age = age
    self.tel = tel
  def get_name(self):
    return self.name
  def get_age(self):
    return self.age
  def get_tel(self):
    return self.tel
  
    