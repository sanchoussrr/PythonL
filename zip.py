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
