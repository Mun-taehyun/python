# dictionary.py

# Java                  Map HashMap Hashtable
# JavaScript            JSON
# Python                Dictionary 사전

#{key: value, key: value}
# 순서는 상관 없다
# 반복문을 돌릴 수 없다. index가 없다
# 키로 값을 꺼낸다
# 인덱싱 슬라이싱 불가능

kim = {"name": "김유신", "age": 20, "tel": "1111-2222", "address": "서울시"}
print(kim)                      # {'name': '김유신', 'age': 20, 'tel': '1111-2222', 'address': '서울시'}
print(kim.get("name"))          # 김유신
print(kim["name"])              # 김유신

print(kim.keys())               # dict_keys(['name', 'age', 'tel', 'address'])
print(type(kim.keys()))         # <class 'dict_keys'>
# print(kim.keys()[0])          # error
print(kim.values())             # dict_values(['김유신', 20, '1111-2222', '서울시'])
print(type(kim.values()))       # <class 'dict_values'>

# 추가
kim["hobby"] = "독서"
print(kim)                      # {'name': '김유신', 'age': 20, 'tel': '1111-2222', 'address': '서울시', 'hobby': '독서'}
# 수정
kim["tel"] = "9999-9999"
print(kim)                      # {'name': '김유신', 'age': 20, 'tel': '9999-9999', 'address': '서울시', 'hobby': '독서'}

# in not in 가능
print("id" in kim.keys())       # False
print("9999-9999" in kim.values()) # True

# 삭제
del kim["age"]
print(kim)                      # {'name': '김유신', 'tel': '9999-9999', 'address': '서울시', 'hobby': '독서'}

for key, value in kim.items():  # items() Tuple return
  print(key, value)

