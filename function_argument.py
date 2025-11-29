def sum_nums(*args):
    print(args)
    print(type(args))
    print(args[0])
    return sum(args)


print(sum_nums(2, 3, 7))


def get_post_info(name, net_worth, year):
    info = f"{name} has a net worth of {net_worth} in {year}"
    return info


info = get_post_info('Alex Boziev', 2000000000, 2026)
print(info)


def get_post_info(name, net_worth, year):
    info = f"{name} has a net worth of {net_worth} in {year}"
    return info


info = get_post_info(name='Alex Boziev', net_worth=200_000_000_000, year=2026)
print(info)


def get_post_info(**person):
    print(person)
    print(type(person))
    info = (
        f"{person["name"]} have"
        f"{person['net']} in dollars"
    )
    return info


info = get_post_info(name='Alex', net=25)
print(info)


def merge_lists_to_dict(car, model):
    a = zip(car, model)
    b = dict(a)
    return b


res_one = merge_lists_to_dict(car=['a', 'b', 'c'], model=[10, True, []])
print(res_one)
res_two = merge_lists_to_dict(model=[{}, True, 10], car=['abc'])
print(res_two)
rest_three = merge_lists_to_dict(['a', True, 100], model=['abc'])
print = (rest_three)
# ErrorSyntaxError: positional argument follows keyword argument
# rest_three = merge_lists_to_dict(model=['abc'], ['a', True, 100])
# print = (rest_three)


def merge_lists_to_dict(car, year_const):
    info1 = f"{car} was constructed in {year_const}"
    return info1


info1 = print(merge_lists_to_dict(car="Volvo", year_const=1927))
info2 = print(merge_lists_to_dict('Volvo', year_const=1927))
info3 = print(merge_lists_to_dict('Volvo', 1927))


def update_car_info(**car):
    car['is_available'] = True
    return car


print(update_car_info(brand='Volvo', price=20_000))
# Error - TypeError: update_car_info() takes 0 positional arguments but 2 were given
# print(update_car_info('Volvo', 20_000))
