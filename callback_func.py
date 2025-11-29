def other_fn():
    pass


def fn_with_callback(callback_fn):
    callback_fn()


fn_with_callback(other_fn)


def print_number_info(num):
    if (num % 2) == 0:
        print('Enter number is even')
    else:
        print('Enter number is odd')


def process_number(num, callback_fn):
    callback_fn(num)


entered_num = int(input("Enter any number"))
process_number(entered_num, print_number_info)


def nums(num):
    if (num % 2 * 3) == 0:
        print('You fool')
    else:
        print('Clever Boy!')


def callback(num, callback_nums):
    callback_nums(num)


enter = int(input("ENTER YOUR NUMBER BOI :>"))
callback(enter, nums)


def print_number_info(num):
    if (num % 2) == 0:
        print('Enter number is even')
    else:
        print('Enter number is odd')


def print_squre(num):
    print("Square of the num is", num * num)


def process_number(num, callback_fn):
    callback_fn(num)


entered_num = int(input("Enter any number"))
process_number(entered_num, print_number_info)
process_number(entered_num, print_squre)


def send_data(data):
    pass


def process_data(input, send):
    update = input.copy()
    send(update)


print(process_data({"name": 'Bogdan'}, send_data))


def start(num):
    if (num == 0):
        print('Hello World!')
    else:
        print('Goodbye World')


def finish(num, callback):
    callback(num)


star_for_finish = input(str('Enter you number: '))
finish(star_for_finish, start)
