# list.py


# c           배열        int m[3]                int m = {10, 20, 30}    변경불가능    포인터연산
# Java        배열        int[] m = new int[3]    int m = {10, 20, 30}    변경불가능    연산불가능
#             컬렉션      Vector<Integer> v = new Vector(3);              변경가능      연산불가능
# JavaScript  배열        let m = [];             let m =[10, 20, 30]     변경가능      +는 출력. 나머지는 불가능
# Python      List        m = []                  m = [10, 20, 30]        변경가능      연산가능

# in not in 연산 가능
# indexing 가능
# slicing 가능

# fruits                0   1   2   3   4   5    6
# 0 "banana"          | b | a | n | a | n | a | \0 |
# 1 "apple"           | a | p | p | l | e | /0 |
# 2 "orange"          | o | r | a | n | g | e | \0 |
# 3 "grape"           | g | r | a | p | e | /0 |
fruits = ["banana", "apple", "orange", "grape"]
print("melon" in fruits)                    # False
print("melon" not in fruits)                # True

print(fruits[2])                            # orange
print(fruits[2][1])                         # r

print(fruits[:])                            # ['banana', 'apple', 'orange', 'grape']
print(fruits)                               # ['banana', 'apple', 'orange', 'grape']
print(fruits[:2])                           # ['banana', 'apple']   endidnex -1
print(fruits[1:])                           # ['apple', 'orange', 'grape']
print(fruits[:-2])                          # ['banana', 'apple']
print(fruits[:2][1])                        # apple
print(fruits[:1])                           # ['banana']
# print(fruits[:1][1])                      # error

# 추가 삽입 삭제 가능
print(len(fruits))                          # 4
print(max(fruits))                          # orange
print(min(fruits))                          # apple
fruits.append("melon"); print(fruits)       # ['banana', 'apple', 'orange', 'grape', 'melon']
# fruits[5] = "pear"; print(fruits)         # error
fruits.append("apple"); print(fruits)       # ['banana', 'apple', 'orange', 'grape', 'melon', 'apple']
print(fruits.count("apple"))                # 2
fruits.insert(2, "pear"); print(fruits)     # ['banana', 'apple', 'pear', 'orange', 'grape', 'melon', 'apple']
fruits.remove("apple"); print(fruits)       # ['banana', 'pear', 'orange', 'grape', 'melon', 'apple']
fruits.sort(); print(fruits)                # ['apple', 'banana', 'grape', 'melon', 'orange', 'pear']
fruits.sort(reverse=True); print(fruits)    # ['pear', 'orange', 'melon', 'grape', 'banana', 'apple']

# int[] a = {10, 20}
# int[] b = {30, 40}
# int[] c = {50, 60}
# int[][] m = {a, b, c}

menu = ["라면", "햇반", "김치", "계란"]
shop = [fruits, menu]
print(type(shop))                           # <class 'list'>
print(shop)                                 # [['pear', 'orange', 'melon', 'grape', 'banana', 'apple'],
                                            # ['라면', '햇반', '김치', '계란']]
print(shop[1][1])                           # 햇반
print(shop[1][1][1])                        # 반
shop.append("대파"); print(shop)            # [
                                            # 0 ['pear', 'orange', 'melon', 'grape', 'banana', 'apple'],
                                            # 1 ['라면', '햇반', '김치', '계란'],
                                            # 2  '대파'
                                            # ]
shop[1].append("김밥"); print(shop)         # [
                                            # 0 ['pear', 'orange', 'melon', 'grape', 'banana', 'apple'],
                                            # 1 ['라면', '햇반', '김치', '계란', '김밥'],
                                            # 2  '대파'
                                            # ]                                            
print(shop[1][1:3])                         # ['햇반', '김치']
# shop.remove(0); print(shop)               # error
# shop.remove("김밥"); print(shop)          # error
shop[1].remove("김밥")
shop.remove("대파")   
print(shop)                                 # [
                                            # 0 ['pear', 'orange', 'melon', 'grape', 'banana', 'apple'],
                                            # 1 ['라면', '햇반', '김치', '계란'],
                                            # ]

# 연산가능
a = [1, 2, 3]
b = [10, 20, 30]
print(a, b)                                 # [1, 2, 3] [10, 20, 30]
print(a + b)                                # [1, 2, 3, 10, 20, 30]         + 붙여라
# 1차원 list + 1차원 list   -> 1차원 list
# print(a - b)                              # error
# print(a * b)                              # error
# print(a / b)                              # error
print(a * 3)                                # [1, 2, 3, 1, 2, 3, 1, 2, 3]   3번 나열한 리스트
