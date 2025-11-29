my_list = [True, 10, 'abc']
for elem in my_list:
    print(elem)

tuples = ('1920x1080', True, 27)
for elem in tuples:
    print(elem)

my_object = {
    'x': 10,
    'y': True,
    'z': 'abc'
}
for n in my_object:
    print(n, my_object[n])

my_object = {
    'x': 10,
    'y': True,
    'z': 'abc'
}
for n in my_object:
    print(n, my_object[n])

for el in ['a', 'b', 'c']:
    print(type(el))
    print(el)

print(el)

my_dict = {"name": 'Maurice Lacroix', "price": 1000, "stock": 10}
for el in my_dict:
    print(type(el))
    print(el)
    print(my_dict[el])

my_object = {
    'name': 'John Doe',
    'age': 30,
}
for item in my_object.items():
    key, value = item
    print(key, value)

my_object = {
    'name': 'John Doe',
    'age': 30,
}
for item, value in my_object.items():
    print(item, value)

video_ids = {1435, 2345, 3456, 7809, 8901, 1234, 5678}

for id in video_ids:
    print(id)

my_name = 'Alex'
for char in my_name:
    print(char)

for n in range(10):
    print(n)

for odd_num in range(1, 100, 2):
    print(odd_num)

my_object = {'brand': 'Maurice Lacroix', 'price': 1000, 'stock': 10}


def dict_to_list(my_object):
    diction = list(my_object)
    return diction


for item, value in dict_to_list(my_object.items()):
    print(item, value)
if (my_object['price'] is int):
    my_object['price']*2
    print(my_object['price'])


def dict_to_list(my_object):
    list_for_convertion = []
    for k, v in my_object.items():
        if type(v) == int:
            v *= 2
        list_for_convertion.append((k, v))
    return list_for_convertion


print(dict_to_list({'brand': 'Maurice Lacroix', 'price': 1000, 'stock': 10}))


def filter_list(list_to_filter, value_type):
    filtered_list = []
    for elem in list_to_filter:
        if type(elem) == value_type:
            filtered_list.append(elem)
    return filtered_list


print(filter_list([35, True, 'abc', 10.5], int))
print(filter_list([35, True, 'abc', 10.5], str))
print(filter_list([35, True, 'abc', 10.5], bool))
print(filter_list([35, True, 'abc', 10.5], float))


def filter_list(list_to_filter, value_type):
    filtered_list = []
    for elem in list_to_filter:
        if isinstance(elem, value_type):
            filtered_list.append(elem)
    return filtered_list


print(filter_list([35, True, 'abc', 10.5], int))
print(filter_list([35, True, 'abc', 10.5], str))
print(filter_list([35, True, 'abc', 10.5], bool))
print(filter_list([35, True, 'abc', 10.5], float))


def filter_list(list_to_filter, value_type):
    filtered_list = []
    for elem in list_to_filter:
        if type(elem) == value_type:
            filtered_list.append(elem)
    return filtered_list


print(filter_list([35, True, 'abc', 10.5], int))
print(filter_list([35, True, 'abc', 10.5], str))
print(filter_list([35, True, 'abc', 10.5], bool))
print(filter_list([35, True, 'abc', 10.5], float))


def filter_list(list_to_filter, value_type):
    def check_element_type(elem):
        return type(elem) is value_type
    return list(filter(check_element_type, list_to_filter))


res = filter_list([1, 10, 'abc', 2.5], float)
print(res)


def filter_list(list_to_filter, value_type):

    return list(filter(lambda elem: type(elem) is value_type, list_to_filter))


res = filter_list([1, 10, 'abc', 2.5], float)
print(res)

