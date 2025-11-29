my_number = 21.5
print('is int') if type(my_number) is int else print('is not int')

product_qty = 10
print('in stock' if product_qty > 0 else 'out of stock')

temp = +24
weather = 'hot' if temp > 18 else 'cold'
print(weather)

my_img = ('1920', '1080')

info = f"{my_img[0]} x {my_img[1]}"if len(
    my_img) == 2 else "Incorect"
print(info)

my_img = ('1920', '1080')

print(f"{my_img[0]} x {my_img[1]}")if len(
    my_img) == 2 else print("Incorect")

my_img = ('1920', '1080')
print(len(my_img))
if len(my_img) == 2:
    info = f"{my_img[0]} x {my_img[1]}"
else:
    info = 'Incorect'

print(info)
my_symbols = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 45, 6, 6, 7, 8, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 45, 6, 6, 7, 8, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 45, 6, 6,
              7, 8, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 45, 6, 6, 7, 8, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 45, 6, 6, 7, 8, 2, 3, 4, 5, 6, 7, 8, 9, 0, 45, 6, 6, 7, 8,]
print(len(my_symbols))
information = 'string is tooooooo looooooong' if (
    len(my_symbols)) > 79 else 'string is tooooooo short'
print(information)
