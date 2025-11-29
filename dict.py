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
