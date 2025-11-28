# set.py

# 집합
# index가 없다
# 정렬 중복이 불가능

a = {1, 2, 3}
b = {4, 5, 6}
print(a, b)                       # {1, 2, 3} {4, 5, 6}
# print(a + b)                    # error
a.add(4); print(a)                # {1, 2, 3, 4}
a.update(b); print(a)             # {1, 2, 3, 4, 5, 6}
a.remove(4); print(a)             # {1, 2, 3, 5, 6}     없으면 에러
a.discard(5); print(a)            # {1, 2, 3, 6}        없으면 무시

# 집합
grupa = set(["korea", "china", "japan"])
print(grupa)                      # {'korea', 'china', 'japan'}
grupb = grupa.copy()
print(grupb)                      # {'korea', 'china', 'japan'}
grupb.add("taiwan")
grupb.add("hongkong")
print(grupb)                      # {'taiwan', 'hongkong', 'china', 'korea', 'japan'}
grupa.add("singapore")

print(grupa | grupb)              # 합집합    {'taiwan', 'korea', 'singapore', 'china', 'japan', 'hongkong'}
print(grupa.union(grupb))         # 합집합    {'taiwan', 'korea', 'singapore', 'china', 'japan', 'hongkong'}

print(grupa & grupb)              # 교집합    {'china', 'japan', 'korea'}
print(grupa.intersection(grupb))  # 교집합    {'china', 'japan', 'korea'}

print(grupb - grupa)              # 차집합    {'hongkong', 'taiwan'}
print(grupb.difference(grupa))    # 차집합    {'hongkong', 'taiwan'}


