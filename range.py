my_range = range(7)
print(type(my_range))
print(my_range)
print(list(my_range))

rangess = range(10, 20, 3)
print(list(rangess))

print(rangess[0])
print(rangess[3])

for n in rangess:
    print(n)

my_range = range(5)
print(my_range)
print(type(my_range))
print(my_range[-1])
for n in my_range:
    print(n)

for n in range(5):
    print(n)


print(set(range(12, 25, 5)))
print(tuple(range(12, 25, 5)))
print(list(range(12, 25, 5)))

my_range = range(5)
print(my_range.start)
print(my_range.stop)
print(my_range.step)

my_range = range(10, 30, 3)
print(my_range.index(19))

my_range = range(10, 30, 3)
print(my_range.count(30))

my_nums = range(5, 20, 2)
list = []
for n in my_nums:
    list.append(n)
print(list)
