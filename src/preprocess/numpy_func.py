# numpy_func.py
import numpy as np

a = np.arange(15).reshape(3,5)
print(a)
print(a.shape)
print(a.ndim)
print(a.dtype)
print(a.itemsize)
print(a.size)
print(type(a))
print()

# 함수 #
# 자료형 호환
# 튜플
b = (10, 20, 30, 40)
bb = np.array(b)
print(type(bb))
b = tuple(bb)
print(type(b))

# 셋
c = {1, 2, 3, 4, 5}
cc = np.array(c)
print(type(cc))
# c = set(cc)                   # error
# print(type(c))

# 리스트
d = [2, 4, 6, 8 ,10]
dd = np.array(d)
print(type(dd))
d = list(dd)
print(type(d))

import random
random.seed(46)
m = [random.randint(-10, 10) for _ in range(10)]
print(type(m))
print(m)
print(np.abs(m))
print(np.sqrt(np.abs(m)))
print(np.square(m))
print(np.isnan(m))
print(np.sum(m))
print(np.mean(m))
print(np.median(m))
print(np.max(m))
print(np.min(m))
print(np.argmax(m))
print(np.argmin(m))
print(np.sort(m))
print(np.sort(m)[::-1])

w = [[1, 2, 3], [4, 5, 6]]
print(w)
print(np.shape(w))
print(np.sum(w))
print(np.sum(w, axis=0))
print(np.sum(w, axis=1))
print(np.mean(w))
print(np.mean(w, axis=0))
print(np.mean(w, axis=1))
print(np.median(w))
print(np.median(w, axis=0))
print(np.median(w, axis=1))
print(np.max(w))
print(np.max(w, axis=0))
print(np.max(w, axis=1))

a = [i for i in range(1, 7)]
b = [i for i in range(0, 26, 5)]
print(np.var(a))
print(np.var(b))
print(np.std(a))
print(np.std(b))
print(np.std(w))
print(np.std(w, axis=0))
print(np.std(w, axis=1))

c = [i for i in range(10, 51, 10)]
# print(c + 2)                      # error
print(np.array(c) + 2)              # element wise
d = [i for i in range(1, 6)]
print(c + d)
print(np.array(c) + np.array(d))    # element wise
# print(c - d)                      # error
print(np.array(c) - np.array(d))    # element wise
# print(c * d)                      # error
print(np.array(c) * np.array(d))    # element wise
# print( c ** 2)
print(np.array(c) ** 2)
print(np.sin(c))
# print(c < 30)
print(np.array(c) < 30)
print()
cc = np.array(c)
dd = np.array(d)
print(np.add(cc, dd))
print(np.subtract(cc, dd))
print(np.multiply(cc, dd))
print(np.divide(cc, dd))

