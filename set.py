my_nums = {'apple', "banan", 'lime'}
other_nums = {'banan', 'lime', "apple"}
print(my_nums == other_nums)
ids = {1, 2, 2, 3, 4, 45, 45, 3, 4}
inputs = {True, 'hi'}
print(ids)

my_set = set()
print(len(my_set))
print(type(my_set))

photo_s = {'1920x880', '880x660'}
photo_s.add('1023x768')
print(photo_s)

photo_s = {'1920x880', '880x660'}
photo_si = ('1023x768', '670x280')
all_sizes = photo_s.union(photo_si)
print(all_sizes)

photo_s = {'1920x880', '880x660'}
photo_si = ('1920x880', '670x280')
common_s = photo_s.intersection(photo_si)
print(common_s)

nums = {12, 41, 45, 3}
numss = {14, 46, 8, 4}
res = numss.issubset(nums)
print(res)


my_set = {'abc', 'd', "f", "y"}
other_set = {'a', 'f', 'd'}
print(my_set.difference(other_set))
print(my_set & other_set)
print(my_set.discard('d'))
my_set.remove('abc')
print(my_set)
copied = my_set.copy()
my_set.add('t')
copied.add('l')
print(my_set)
print(copied)
print(my_set & copied)

my_set = {'abc', 'd', "f", "y"}
other_set = {'a', 'f', 'd'}
copied = my_set.copy()
my_set.add('t')
copied.add('l')
print(my_set & copied)
print(my_set.symmetric_difference(copied))


a = {'abc', 'd', "f", "y"}
b = {'a', 'f', 'd'}
print((a | b) - (a & b))

my_nums = {1, 3, 4, 7, 89, 90}
print(my_nums)
my_nums.add(92)
my_nums.remove(3)
print(my_nums)
my_nums2 = {1, 3, 92, 78, 64}
overall = my_nums.intersection(my_nums2)
print(overall)
overall2 = my_nums.issubset(my_nums2)
print(overall2)
list_int = list(overall)
print(list_int)
list_int.append(4)
list_int.pop(1)
print(list_int)
dict_int = tuple(my_nums)
print(dict_int)
