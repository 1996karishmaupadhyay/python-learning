import numpy as np
import array as arr
a=np.array([1,2,3,4,5])
print(a)
print(a*2)

b=arr.array('i',[1,2,3,4,5])
print(b)
print(b[0])
b.insert(2,9)
print(b)
b.remove(1)
print(b)
b.pop(1)
print(b)
print(b[:-1])
print(b[1:])
print(b[:2])
print(b[1:2])