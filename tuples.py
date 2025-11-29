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
