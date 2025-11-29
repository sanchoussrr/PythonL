
# СПИСКИ
# Список - это упорядоченная коллекция элементов, которая может содержать элементы различных типов.
from datetime import date
from copy import deepcopy
my_brands = ['Nike', 'Adidas', 'Puma', 'Reebok', 'Under Armour']
other_brands = ['New Balance', 'Converse', 'Vans', 'Fila', 'Asics']
print(len(my_brands))
print(len(other_brands))
print(my_brands[0])
print(other_brands[0])
print(my_brands[-1])
print(other_brands[-1])
print(my_brands[-0])
my_brands[0] = 'Jordan'
other_brands[0] = 'Saucony'
print(my_brands)
print(other_brands)
del my_brands[0]
del other_brands[3]
print(my_brands)
print(other_brands)
print(len(my_brands))
print(len(other_brands))


apple_prd = [
    {
        'name': 'MackBook Pro 13',
        "price": 340 + 230 + 129 + 43.50
    },
    {
        "name": 'MackBook Air 13',
        'price': 620 - 500 + 128
    }
]
print(len(apple_prd))
print(int(apple_prd[0]['price']))
print(float(apple_prd[1]['price']))

laptop = "Mackbook"
phone = 'Iphone'

apple = [laptop, phone]
print(apple)


volvo_models = []
volvo_models.append('XC90')
volvo_models.append('XC 60')
volvo_models.append('XC40')
volvo_models.append('S90')
volvo_models.append('V90')

print(volvo_models)
print(len(volvo_models))

volvo_models.pop()
print(volvo_models)
print(len(volvo_models))

volvo_models.pop(0)
print(volvo_models)
print(len(volvo_models))

removed_model = volvo_models.pop()
print(removed_model)
print(volvo_models)
print(len(volvo_models))


numbers = [10, 4, 2, 5, 6, 1, 0, -3, 2]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)

greetengs = 'Hello, World!'
greetengs_let = list(greetengs)

print(greetengs_let)


ratings = [2.0, 3.4, 5.6, 7.8, 9.0]
print(min(ratings))
print(max(ratings))
print(sum(ratings))

print(sum(ratings) / len(ratings))

ratings1 = [2.0, 3.4, 5.6, 7.8, 9.0]
ratings2 = [4, 3, 5, 7, 9]
ratings3 = ratings1. __add__(ratings2)
print(ratings3)

ratings1 = [2.0, 3.4, 5.6, 7.8, 9.0]
first = ratings[:]
print(first)

my_cars = ['Volvo', 'BMW', 'Ford', 'Mazda', 'Toyota']
copied_cars = my_cars[:]
copied_cars.append('Audi')
print(my_cars)
print(copied_cars)

my_cars = ['Volvo', 'BMW', 'Ford', 'Mazda', 'Toyota']
copied_cars = my_cars.copy()
copied_cars.append('Audi')
print(my_cars)
print(copied_cars)


my_cars = ['Volvo', 'BMW', 'Ford', 'Mazda', 'Toyota']
copied_cars = copied_cars2 = list(my_cars)
copied_cars.append('Audi')
copied_cars2.append('Marcedes')
print(my_cars)
print(copied_cars)


my_n = [2, 0, 3, 5]
other_n = my_n.copy()
my_n.append(7)
other_n.clear()
print(id(my_n))
print(id(other_n))
print(my_n, other_n)

# task1
my_list = [1, 'abc', "🙂", 4.5, True]
my_list.pop(2)
print(my_list)
print(len(my_list))
my_list.reverse()
print(my_list)
my_list2 = ['Volvo', 4]
print(my_list2)
my_list.extend(my_list2)
print(my_list)

# task2
my_c = ["volvo", "bmw", "mercedes"]
my_a = ["audi", "toyota", "ford"]
my_ca = my_a.__add__(my_c)
print(dir(my_ca))
print(my_ca)

# СЛОВАРИ
# Словарь - это неупорядоченная коллекция элементов, которая содержит пары ключ-значение.
my_motorbike = {
    'brand': 'Kawasaki',
    'model': 'Ninja',
    'year': 2019,
    'color': 'black',
    "price": 1000000

}

print(my_motorbike['brand'])
print(my_motorbike['year'])
print(my_motorbike['color'])
print(my_motorbike.get('model'))
my_motorbike['price'] = 2000000
print(my_motorbike['price'])

my_motorbike['model'] = 'GLE S COUPE'
print(my_motorbike['model'])

my_motorbike['engine'] = "Zxc-09-12"
print(my_motorbike)

del my_motorbike['engine']
print(my_motorbike)

key_name = 'brand'
key_name2 = 'model'
my_motorbike[key_name] = 'Yamaha'
my_motorbike[key_name2] = 'R1'
print(my_motorbike)


my_car = {
    'brand': 'Volvo',
    'model': 'XC90',
    'year': 2020,
    'color': 'black',
    'price_info': {
        'price': 1000000,
        'credit': True
    }
}

print(my_car['price_info']['price'])
print(my_car['price_info']['credit'])


car_brand = 'Mercedes-Benz'
car_model = 'S-class Maybach'
car_price = 2000000

my_a = {
    "brand": car_brand,
    'model': car_model,
    "price": car_price,
}
print(my_a)

print(len(my_a))
del my_a['brand']
print(my_a)
print(len(my_a))

print(my_a.get('color'))
print(my_a.get('model'))
print(my_a.get('price'))
print(my_a.get('brand', 'Not found'))


my_disk = {}
# print(id(my_disk))
# print(type(my_disk))

my_disk['brand'] = 'Samsung'
my_disk['price'] = 100
# print(my_disk)

new_disk = my_disk.copy()
new_disk['type'] = 'ssd'
print(my_disk)
print(new_disk)


print(len(my_disk))

my_list = [['first', 0,], ['second', True]]
my_disct = dict(my_list)
print(my_disct)

# 1
my_car = {}
# 2
first_key = input('Input a key 1, please:')
second_key = input('Input a key 2, please:')
third_key = input('Input a key 3, please:')

first_value = input('Input a key, please:')
second_value = input('Input a value, please:')
third_value = input('Input a value, please:')

my_car[first_key] = first_value
my_car[second_key] = second_value
my_car[third_key] = third_value
# 3
print(my_car)

# 1
my_car = {}
# 2
first_key = input('Input a key 1, please:')
second_key = input('Input a key 2, please:')
third_key = input('Input a key 3, please:')

first_value = input('Input a key, please:')
second_value = input('Input a value, please:')
third_value = input('Input a value, please:')

my_car[first_key] = first_value
my_car[second_key] = second_value
my_car[third_key] = third_value
# 3
print(my_car)


# КОРТЕЖИ
# Кортеж - это неизменяемая упорядоченная коллекция элементов.

cars = (
    {
        'make': 'Ford',
        'model': 'Fiesta',
        'mileage': 23000,
        'fuel_consumed': 460
    },
    {
        'make': 'Ford',
        'model': 'Focus',
        'mileage': 17000,
        'fuel_consumed': 350
    },
    {
        'make': 'Mazda',
        'model': 'MX-5',
        'mileage': 49000,
        'fuel_consumed': 900
    },
    {
        'make': 'Mini',
        'model': 'Cooper',
        'mileage': 31000,
        'fuel_consumed': 235
    }
)
print(cars[1]['mileage'])
cars[1]['mileage'] = 17100
print(cars[1]['mileage'])
print(cars[1].get('mileage'))


my_car = 'Ford'
car_model = 'Fiesta'
mileage = 23000

car = (my_car, car_model, mileage)
print(car)

ids = (12, 22, 34, 56)
if ids == [10]:
    print([10])
else:
    print("You have only:")
    print(len(ids))


io = (2, 3, 4, 5, 6)
oi = ('abc', 'bbc')
all_ids = io + oi
print(all_ids)

cars_cnt = ('Volvo', "Mercedes", 'BMW')
print(cars_cnt.index('Volvo'))

cars_cnt_list = list(cars_cnt)
cars_cnt_list.append(351)

print(cars_cnt_list)
cars_cnt_tuple = tuple(cars_cnt)
print(cars_cnt_tuple)

num_tuple = (1, 2, 3, 4, 5, 6, 78,)
print(num_tuple)
str_tuple = ('anc', 'abc', 'chjm')
print(str_tuple)
ovr_tuple = num_tuple.__add__(str_tuple)
print(ovr_tuple)

# Наборы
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

# диапазоны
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

# zip functions
fruits = ['apple', 'banan', 'orange', 'kiwi']
quantities = [100, 75, 50, 150]
availability = [True, False, True]
fruit_quantity_zip = zip(fruits, quantities, availability)
print(fruit_quantity_zip)
print(type(fruit_quantity_zip))
fruit_list = list(fruit_quantity_zip)
print(fruit_list)

fruits = ['apple', 'banan', 'orange', 'kiwi']
quantities = [100, 75, 50, 150]
fruit_quantity_zip = zip(fruits, quantities)
fruit_list = dict(fruit_quantity_zip)
print(fruit_list)

apple_prd = ['MacBook', 'Iphone', "Ipad", "Apple Watch"]
apple_prc = [860, 1200, 420, 230]
ovr_apple = zip(apple_prd, apple_prc)
print(ovr_apple)
print(dict(ovr_apple))

# Изменяемые объекты в Пайтон

my_number = 10
print(id(my_number))

other_number = 10
print(id(other_number))

print(id(10))

info = {
    'brand': 'Volvo',
    'price': 200000
}

print(id(info['price']))
print(id(info['brand']))
info_copy = info
print(id(info))
print(id(info_copy))
info['model'] = 'XC90'
print(info['model'])
print(info_copy['model'])
print(info)
info_copy['model'] = 'V90'
print(info['model'])
print(info_copy['model'])

info = {
    'brand': 'Volvo',
    'price': 200000
}
info_copy = info.copy()
info_copy['model'] = 'S90'
print(info_copy)
print(id(info_copy))
print(info)
print(id(info))
# не копируються при изменяемых объектах
info = {
    'brand': 'Volvo',
    'price': 200000,
    'model': []
}
info_copy = info.copy()
info_copy['model'].append('V90 CrossCountry')
print(info)
print(info_copy)

info = {
    'brand': 'Volvo',
    'price': 200000,
    'model': []
}
info_deepcopy = deepcopy(info)
info_deepcopy['model'].append('V90 CrossCountry')
print(info)
print(info_deepcopy)

info = {
    'brand': 'Volvo',
    'price': 200000,
    'model': []
}
info_copy = info.copy()
info_copy['model'].append('V90 CrossCountry')
info['model'].append('S800 CrossCountry')
info['new'] = 10
print(info)
print(info_copy)

# functions


def sum(a, b):
    c = a + b
    print(c)


a = 5
b = 3
sum(a, b)
a = 8
b = 12
sum(a, b)

print(type(sum))


def sum(a, b):
    a = a + 1
    c = a + b
    f = (a.__pow__(b))
    return c, f


res = list(sum(10, 3))
print(res)


def sum(a, b):
    a = a + 1
    c = a + b
    f = (a.__pow__(b))
    if c > f:
        print("C is bigger, go study math mate!")
    else:
        print("Yeah, you right, do you study in MIT?")
    if c < f:
        print(str("Your grade is:"), int("12"))
    else:
        print(str("Your grade is:"), int('0'))
    return c, f


def summ(c, d):
    c = c + 1
    h = c + d
    e = (c.__pow__(d))
    if h > e:
        print("C is bigger, go study math mate!")
    else:
        print("Yeah, you right, do you study in MIT?")
    if h < e:
        print(str("Your grade is:"), int("12"))
    else:
        print(str("Your grade is:"), int('0'))
    return h, e


tes = summ(4, 8)
res = sum(10, 3)

print(tes)
rest = 'Here it is the right answer:'
print(rest)
print(res)


def my_fn():
    pass


print(my_fn())


def num(a, b):
    a = a + 1
    c = a + b
    return c


num_one = 13
num_two = 23
res = num(num_one, num_two)
print(res)
print(num_one)


def increase_person_age(person):
    print(id(person))
    person['age'] += 1
    return person


person_one = {
    'name': 'Alex',
    "age": 15
}
print(id(person_one))
increase_person_age(person_one)
print(person_one['age'])


def increase_person_age(person):
    person_copy = person.copy()
    person_copy['age'] += 1
    return person_copy


person_one = {
    'name': 'Alex',
    "age": 15
}

print(id(person_one))
new_person = increase_person_age(person_one)
print(person_one['age'])
print(new_person['age'])


def merge_lists_to_dict(car, model):
    a = zip(car, model)
    b = dict(a)
    return b


auto = (merge_lists_to_dict(['Volvo'], ['x5']))
auto2 = (merge_lists_to_dict(['BMW'], ['xc5']))
print(auto)
print(auto2)

# Аргументы функций


def sum_nums(*args):
    print(args)
    print(type(args))
    print(args[0])
    return sum(args)


print(sum_nums(2, 3, 7))


def get_post_info(name, net_worth, year):
    info = f"{name} has a net worth of {net_worth} in {year}"
    return info


info = get_post_info('Alex Boziev', 2000000000, 2026)
print(info)


def get_post_info(name, net_worth, year):
    info = f"{name} has a net worth of {net_worth} in {year}"
    return info


info = get_post_info(name='Alex Boziev', net_worth=200_000_000_000, year=2026)
print(info)


def get_post_info(**person):
    print(person)
    print(type(person))
    info = (
        f"{person["name"]} have"
        f"{person['net']} in dollars"
    )
    return info


info = get_post_info(name='Alex', net=25)
print(info)


def merge_lists_to_dict(car, model):
    a = zip(car, model)
    b = dict(a)
    return b


res_one = merge_lists_to_dict(car=['a', 'b', 'c'], model=[10, True, []])
print(res_one)
res_two = merge_lists_to_dict(model=[{}, True, 10], car=['abc'])
print(res_two)
rest_three = merge_lists_to_dict(['a', True, 100], model=['abc'])
print = (rest_three)
# ErrorSyntaxError: positional argument follows keyword argument
# rest_three = merge_lists_to_dict(model=['abc'], ['a', True, 100])
# print = (rest_three)


def merge_lists_to_dict(car, year_const):
    info1 = f"{car} was constructed in {year_const}"
    return info1


info1 = print(merge_lists_to_dict(car="Volvo", year_const=1927))
info2 = print(merge_lists_to_dict('Volvo', year_const=1927))
info3 = print(merge_lists_to_dict('Volvo', 1927))


def update_car_info(**car):
    car['is_available'] = True
    return car


print(update_car_info(brand='Volvo', price=20_000))
# Error - TypeError: update_car_info() takes 0 positional arguments but 2 were given
# print(update_car_info('Volvo', 20_000))

# Параметры функций по умолчанию


def mult_by_factor(value, multiplier=5):
    return value * multiplier


print(mult_by_factor(10, 2))
print(mult_by_factor(5))


def get_weekday():
    return date.today().strftime('%A')


def create_new_post(post, weekday=get_weekday()):
    post_copy = post.copy()
    post_copy['created_on_weekday'] = weekday
    return post_copy


initisl_post = {
    'id': 3933,
    'moderator': "Alex"
}
post_with = create_new_post(initisl_post)
print(post_with)


def get_weekday():
    return date.today().strftime('%A')


def create_new_post(post, weekday=get_weekday()):
    post_copy = post.copy()
    post_copy['created_on_weekday'] = weekday
    return post_copy


initisl_post = {
    'id': 3933,
    'moderator': "Alex"
}
post_with = create_new_post(post=initisl_post, weekday='Monday')
print(post_with)


def get_weekday():
    return date.today().strftime('%A')


def create_new_post(post, weekday=get_weekday()):
    post_copy = post.copy()
    post_copy['created_on_weekday'] = weekday
    return post_copy


initisl_post = {
    'id': 3933,
    'moderator': "Alex"
}
post_with = create_new_post(initisl_post)
print(post_with)

# Коллбек Функции


def other_fn():
    pass


def fn_with_callback(callback_fn):
    callback_fn()


fn_with_callback(other_fn)


def print_number_info(num):
    if (num % 2) == 0:
        print('Enter number is even')
    else:
        print('Enter number is odd')


def process_number(num, callback_fn):
    callback_fn(num)


entered_num = int(input("Enter any number"))
process_number(entered_num, print_number_info)


def nums(num):
    if (num % 2 * 3) == 0:
        print('You fool')
    else:
        print('Clever Boy!')


def callback(num, callback_nums):
    callback_nums(num)


enter = int(input("ENTER YOUR NUMBER BOI :>"))
callback(enter, nums)


def print_number_info(num):
    if (num % 2) == 0:
        print('Enter number is even')
    else:
        print('Enter number is odd')


def print_squre(num):
    print("Square of the num is", num * num)


def process_number(num, callback_fn):
    callback_fn(num)


entered_num = int(input("Enter any number"))
process_number(entered_num, print_number_info)
process_number(entered_num, print_squre)


def send_data(data):
    pass


def process_data(input, send):
    update = input.copy()
    send(update)


print(process_data({"name": 'Bogdan'}, send_data))


def start(num):
    if (num == 0):
        print('Hello World!')
    else:
        print('Goodbye World')


def finish(num, callback):
    callback(num)


star_for_finish = input(str('Enter you number: '))
finish(star_for_finish, start)
# Как работать с функциями


def func(value, mult=1):
    """Hello, this is commentary"""
    return value * mult


print(func(5))


def print_number_info(num):
    """
    Prints num info

    Args:
        num (int): Integer number

    Returns:
        int: Same number
    """
    if (num % 2) == 0:
        print('Num is even')
    else:
        print('Num is odd')
    return num


print_number_info()


def my_fn():
    global a
    a = 10


my_fn()
print(a)


a = 10


def my_fn():
    global a
    a = 15


my_fn()
print(a)


c = 4


def my_fn(a, b):
    d = 10
    print(c)
    print(a, b)
    print(dir())


my_fn(3, 5)

# операторы

a = 10
b = a
c = a + b
print(a is b)
print(c is a)

a = 1
b = 1
print(a == b)
print(a.__eq__(b))

a = 1
b = 1
print(a == b)
print(a.__eq__(b))
print(id(a) == id(b))
print(id(a))
print(hex(id(a)))


def func(num):
    if (num / 2 == 0) or (num / 2 < 0):
        print('Good')
    else:
        print('Bad')


def callback(num, callback):
    callback(num)


typing = int(input('Enter your number, please! :'))
callback(typing, func)

my_num = 10
print(+my_num)
my_bool = False
print(+my_bool)
