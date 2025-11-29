from copy import deepcopy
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
