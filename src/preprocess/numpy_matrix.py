# numpy_mateix
# 행렬

# *             원소끼리 곱셉
# @             행렬곱 Matrix product
# .dot()        행렬내적 Dot Product
import numpy as np

a = np.array([[1, 2], [4, 5]])
b = np.array([[7, 8], [10, 11]])
print(a * b)
print(a @ b)
print(b @ a)
print(a.dot(b))
print(b.dot(a))

# print(np.array())           # error
print(np.zeros(10))
print(np.zeros((2, 5)))
print(np.ones(10))
print(np.ones((2, 5)))
print(np.zeros((2, 2, 3)))

print(np.random.randn(5))               # 정규분포
print(np.random.randint(0, 10, 5))      # 0 ~ 9
print(np.random.rand())                 # 균일분포 0.0 <= rand < 1.0
print(np.random.random())               # 0.0 <= rand < 1.0
print(np.random.normal(5, 0.1, 5))
print(np.random.normal(5, 3, 5))

# 슬라이싱 #
c = [i for i in range(10, 20)]
d = np.arange(10, 20)

print(c[:5])
print(d[:5])
print(c[5:-1])
print(d[5:-1])
print(c[5::-1])
print(d[5::-1])
print(c[::3])
print(d[::3])
print()

e=[[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15]]
f=np.arange(1,16).reshape(3, 5)

print(e[2][2])
print(f[2][2])
print(e[2][:])
print(f[2][:])
print(e[1][::-1])
print(f[1][::-1])
print(e[0:2][0:2])
print(f[0:2][0:2])
# print(e[0:2, 0:2])
print(f[0:2, 0:2])
print(f[2:0:-1, 2:0:-1])
print(f[0:2, 4])
print(f[0:2, [0, 3, 4]])
print(f[[0, 2], [0, 2]])

# 전치
# print(e.T)
print(f)
print(f.T)

g = np.arange(45).reshape(3, 3, 5)
print(g)
print(g[1][2][2])
print(g[:2, :2, :2])
print(g[:2, :, :])
print(g[:2, ...])

for i in g:
  for j in i:
    for k in j:
      print(k, end="\t")
    print()
  print()


for i in g.flat:
  print(i, end=" ")
print(type(g.flat))

h = np.arange(30).reshape(2, -1)
print(h)
h = np.arange(30).reshape(-1, 2)
print(h)

k = np.arange(30).reshape(3, 2, -1)
print(k)

# stack / split
aa = np.arange(9).reshape(3, 3)
bb = np.arange(9, 18).reshape(3, 3)
cc = np.arange(18, 27).reshape(3, 3)
dd = np.arange(27, 36).reshape(3, 3)
print(bb)
print(np.hstack((aa, bb)))
ee = np.hstack((np.vstack((aa, cc)), np.vstack((bb, dd))))
print(ee)
print(np.hsplit(ee, 3))
print(np.hsplit(ee, (1, 4)))
print(np.vsplit(ee, (1, 4)))

# 얕은 복사       메모리 할당. 변수만 두 개
# 깊은 복사       메모리 할당이 두 개

aaa = np.array([1, 2, 3])
print(id(aaa))                # 2019297506000
bbb = aaa
print(id(bbb))                # 2019297506000
ccc = np.copy(aaa)
print(id(ccc))                # 2019297506096

# ix_()           여러 배열을 차원으로 묶는다
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
c = np.array([7, 8, 9])
print(np.ix_(a, b, c))

# np.where
a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])
c = np.array([True, False, False, True, True])
print(np.array([x * 100 for x, y, z in zip(a, b, c)]))
print(np.array([x if z else y for x, y, z in zip(a, b, c)]))
print(np.where(c, a, b))
# np.where(조건, 참, 거짓)
print(np.where(a > 3, "크다", "작다"))
print(np.where(c, "참", "거짓"))
print(np.where(np.random.randn(10) > 0.5, 1, 0))

# numpy io
a = np.arange(10)
np.save("src/preprocess/a.npy", a)
aa = np.load("src/preprocess/a.npy")
print(aa)
b = np.arange(11, 20)
np.savez("src/preprocess/ab.npz", x=a, y=b)
ab = np.load("src/preprocess/ab.npz")
x = ab["x"]
y = ab["y"]
print(x)
print(y)