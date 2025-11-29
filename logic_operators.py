not 10
not 0
not 'abc'
not ''
not True
not None

not not 10
not not 0
not not 'abc'
not not ''
not not True
not not None


my_list = [
]
print(not my_list)

my_list = [1, 2]
other_list = ['a', 'b']
print(len(my_list) > 0 or other_list)

my_list = [1, 2]
other_list = {}
print(my_list and other_list)

my_list = [1, 2]

my_list and print('List')


my_dict = {
    'brand': 'Apple',
    'price': 100
}
other_dict = {
    'price': 100,
    'brand': 'Apple'
}
my_dict == other_dict and print('Dicts are equal, ma boi')
my_dict != other_dict and print('Dicts are equal, ma boi')
my_dict == other_dict or print('Dicts are equal, ma boi')
