# for.py

# Java                for (int i; i < 10; i++)
#                     for (int a : 배열 or 컬렉션 or map)
#                     배열 or 컬렉션.forEach(람다함수)
#                     while ()
#                     do ~ while ()

# JavaScript          for (let i=0; i < 10; i++)
#                     for (let a in 배열)           a는 index
#                     for (let a of 배열)           a는 값
#                     for (let [key, value] of Object.entries(JSON 객체))
#                     배열.forEach((index, item, array) => {})       반복만
#                     배열.map((item, index) => {})                  새 배열을 리턴
#                     while ()
#                     do ~ while ()

# Python              for 변수 in List 또는 Tuple 또는 Set:
#                     for key, value in Dictionary.items():
#                     while 조건:

print(list(range(10)))                    # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(list(range(1, 10)))                 # [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(list(range(10, 1, -1)))             # [10, 9, 8, 7, 6, 5, 4, 3, 2]
print(list(range(1, 11, 2)))              # [1, 3, 5, 7, 9]