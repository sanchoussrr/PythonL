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

my_car = {
    'brand': 'Volvo',
    'price': 100_000
}
print('brand' in my_car)
print('year' in my_car)
print('year' not in my_car)

a = 10
b = 20
c = 30
d = 40
e = 50
print(-(a + (b * c) / (d - e)))
print((a + (b * c) / (d - e)))

print(bool(0))
print(bool(0.0))
print(bool(0j))
print(bool({}))
print(bool([]))
print(bool(""))
print(bool(range(0)))
print(bool(set()))
print(not not {'a': 10})
print(not not (1, 2, 3, 4))

my_list = [1, 2]
if len(my_list) > 0:
    print("List ")

if my_list:
    print('List')
