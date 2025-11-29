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
