my_num = 25

if my_num > 0:
    print(my_num, "Positive")

person_info = {
    'age': 25,
}

if not person_info.get('name'):
    print("Name not found")

num_one = 10
num_two = 5
if (num_one > num_two and
    num_two > 0 and
    isinstance(num_one, int) and
        isinstance(num_two, int)):
    print('Both numbers  are ints and positive')

my_number = 21.5

if type(my_number) is int:
    print('Integer')
else:
    print(my_number, 'is not an integer')

my_watch = {
    'price': 200
}

if my_watch.get('brandl'):
    print("Model is", my_watch['brandl'])
else:
    print("Brand not found")

my_number = -10
if my_number > 0:
    print(my_number, "Positive")
elif my_number < 0:
    print(my_number, "Negative")
else:
    print(my_number, "Zero")


def nums_info(a, b):
    if (type(a) is not int) or (type(b) is not int):
        return 'Один з агрументів не є цілим числом'
    if a >= b:
        return f"{a} більше або дорівнює {b}"

    return f"{b} більше {a}"


print(nums_info(True, 10))
print(nums_info(10, 2))
print(nums_info(4, 15))


def nums_info(a, b):
    if (type(a) is not int) or (type(b) is not int):
        info = 'Один з агрументів не є цілим числом'
    elif a >= b:
        info = f"{a} більше або дорівнює {b}"
    else:
        info = f"{b} більше {a}"
    return info


print(nums_info(True, 10))
print(nums_info(10, 2))
print(nums_info(4, 15))


def route_info(dictionaryi):
    if ('distance' in dictionaryi) and (type(dictionaryi['distance']) == int):
        return f"Distance to your destination is {dictionaryi['distance']} km"
    if ('speed' and 'time' in dictionaryi) and (type(dictionaryi['speed'] == int)) and (type(dictionaryi['time'] == int)):
        return f"Distance to you destination is {dictionaryi['speed'] * dictionaryi['time']} km"
    else:
        return "No distance info is available"


print(route_info({'distance': 1870}))
# Distance to your destination is 1870 km
print(route_info({'speed': 120, 'time': 20}))
# Distance to you destination is 2400 km
print(route_info({'brand': 'Toyota', 'model': 'Corolla'}))
# No distance info is available


def route_info(dictionaryi):
    if ('distance' in dictionaryi) and (type(dictionaryi['distance']) == int):
        route_info = f"Distance to your destination is {dictionaryi['distance']} km"
    elif ('speed' and 'time' in dictionaryi) and (type(dictionaryi['speed'] == int)) and (type(dictionaryi['time'] == int)):
        route_info = f"Distance to you destination is {dictionaryi['speed'] * dictionaryi['time']} km"
    else:
        route_info = "No distance info is available"
    return route_info


print(route_info({'distance': 1870}))
# Distance to your destination is 1870 km
print(route_info({'speed': 120, 'time': 20}))
# Distance to you destination is 2400 km
print(route_info({'brand': 'Toyota', 'model': 'Corolla'}))
# No distance info is available


def func(watch_details):
    if ('brand' and 'model' in watch_details):
        return f"This is {watch_details['brand']} and model is {watch_details['model']}"
    if ('price' in watch_details) and 'price' > 2000:
        return f'This watch is expensive and costs {watch_details["price"]}'


print(func({'brand': 'Rolex', 'model': 'Submariner', 'price': 900}))
