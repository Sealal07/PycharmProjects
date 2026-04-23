f = '5 20 8 18 17 7 4 13 14 16 15 3'
d = [int(i) for i in f.split()]
d.sort()
print(d)
for i in d:
    print(i)