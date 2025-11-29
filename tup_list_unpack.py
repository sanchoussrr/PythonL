my_fruitd = ['apple', 'banana', 'cherry']

my_apple, my_banana, my_cherry = my_fruitd

print(my_apple)
print(my_banana)
print(my_cherry)

my_fruitd = ('apple', 'banana', 'cherry')
print(type(my_fruitd))

my_apple, my_banana, my_cherry = my_fruitd

print(my_apple)
print(my_banana)
print(my_cherry)

my_fruitd = ['apple', 'banana', 'cherry']
print(type(my_fruitd))

my_apple, *remaining = my_fruitd

print(my_apple)
print(remaining)

print(type(remaining))

user_profile = {
    'name': 'John Doe',
    'id': 2,
}


def user_info(name, id=0):
    if not id:
        return f'{name} has no id'
    return f'{name} has id: {id}'


def user_infro_2(name=0, id=0):
    if not name:
        return f'{name} is not valid with id: {id}'
    return f'{name} is valid with id: {id}'


print(user_info(**user_profile))
print(user_info(user_profile['name'], user_profile['id']))
print(user_infro_2(user_profile['name'], user_profile['id']))
print(user_info(name=user_profile['name'], id=user_profile['id']))
print(user_infro_2(name=user_profile['name'], id=user_profile['id']))
print(user_infro_2(**user_profile))

data = ['bogdan', 41,]


def user(name, id):
    if not name:
        return f'{name} is not valid with id: {id}'
    return f'{name} is valid with id: {id}'


print(user(*data))

data = ['bogdan', 41,]


def user(name, id):
    if not name:
        return f'{name} is not valid with id: {id}'
    return f'{name} is valid with id: {id}'


print(user(*data))
print(user(data[0], data[1]))
print(user(name=data[0], id=data[1]))

data = ['bogdan', 41, True]


def user(name, id):
    if not name:
        return f'{name} is not valid with id: {id}'
    return f'{name} is valid with id: {id}'


try:
    print(user(*data))
except Exception as e:
    print(e)

lists_of_dicts = [
    {'name': 'John', 'age': 25},
    {'name': 'Alex', 'age': 26},
    {'name': 'Danylo', 'age': 27},
]
my_alex, my_john, my_danylo = lists_of_dicts
print(my_alex)
print(my_john)
print(my_danylo)


def mya_alex(name, age):
    return f'{name} is {age} years old'


print(mya_alex(**my_alex))


def mya_john(name, age):
    return f'{name} is {age} years old'


print(mya_john(**my_john))


def mya_danylo(name, age):
    return f'{name} is {age} years old'


print(mya_danylo(**my_danylo))
