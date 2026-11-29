a=[1,2,3,4,5]
b=list((6,7,8,9,10))
print(a)
print(b)
a[0]=100
print(a)
del a[1]
print(a)
a.append(200)
print(a)
a.insert(1, 300)
print(a)
a.extend([400, 500])
print(a)
a.pop(1)
print(a)
b.clear()
print(b)