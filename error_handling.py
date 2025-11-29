try:
    print(10/0)
except ZeroDivisionError:
    print("Hello World")

print("Hello World 2")

try:
    print("2" + 2)
except TypeError:
    print("Hello World")

try:
    print(10/0)
except ZeroDivisionError as Alex:
    print(type(Alex))
    print(dir(Alex))
    print(str(Alex))
    print(Alex.__str__())
print("Hello World 2")

try:
    print('10' / 0)
except ZeroDivisionError as e:
    print(e)
except TypeError as e:
    print(e)
print("Hello World 2")

try:
    print('10' / 0)
except ZeroDivisionError as e:
    print(e)
except TypeError as e:
    print(e)
else:
    print("No Error")
finally:
    print("This will always run")

try:
    print('10' / 0)
except Exception as e:
    print(e)

try:
    print(10 / 0)
except ZeroDivisionError as e:
    print(isinstance(e, Exception))
    print(isinstance(e, object))
    print(e)
except TypeError as e:
    print(e)
else:
    print("No Error")
finally:
    print("This will always run")


def divide_nums(a, b):
    if b == 0:
        raise ValueError('Cannot divide by zero')
    return a / b


try:
    divide_nums(5, 0)
except Exception as e:
    print(e)
print("hello world")

#


def image_info(dictionary):
    dictionary = {}
    one = dictionary['image_id'] = 5136
    two = dictionary['image_title'] = 'my_cat'
    return f"Image {two}  has id {one}"


try:
    'image_id', 'image_title' in image_info
except TypeError as e:
    print(e)
    print('No dictionary key found')

print(image_info({}))


def image_info(dictionary):
    if ('image_id'not in dictionary) or ('image_title' not in dictionary):
        raise TypeError('Dictionary must have image_id and image_title keys')
    return f"Image '{dictionary['image_title']}' has id {dictionary['image_id']}"


try:
    print(image_info({'image_id': 5136, 'image_title': 'my_cat'}))
except TypeError as e:
    print(e)
print("hello world")
