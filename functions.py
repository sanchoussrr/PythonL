def sum(a, b):
    c = a + b
    print(c)


a = 5
b = 3
sum(a, b)
a = 8
b = 12
sum(a, b)

print(type(sum))


def sum(a, b):
    a = a + 1
    c = a + b
    f = (a.__pow__(b))
    return c, f


res = list(sum(10, 3))
print(res)


def sum(a, b):
    a = a + 1
    c = a + b
    f = (a.__pow__(b))
    if c > f:
        print("C is bigger, go study math mate!")
    else:
        print("Yeah, you right, do you study in MIT?")
    if c < f:
        print(str("Your grade is:"), int("12"))
    else:
        print(str("Your grade is:"), int('0'))
    return c, f


def summ(c, d):
    c = c + 1
    h = c + d
    e = (c.__pow__(d))
    if h > e:
        print("C is bigger, go study math mate!")
    else:
        print("Yeah, you right, do you study in MIT?")
    if h < e:
        print(str("Your grade is:"), int("12"))
    else:
        print(str("Your grade is:"), int('0'))
    return h, e


tes = summ(4, 8)
res = sum(10, 3)

print(tes)
rest = 'Here it is the right answer:'
print(rest)
print(res)


def my_fn():
    pass


print(my_fn())


def num(a, b):
    a = a + 1
    c = a + b
    return c


num_one = 13
num_two = 23
res = num(num_one, num_two)
print(res)
print(num_one)


def increase_person_age(person):
    print(id(person))
    person['age'] += 1
    return person


person_one = {
    'name': 'Alex',
    "age": 15
}
print(id(person_one))
increase_person_age(person_one)
print(person_one['age'])


def increase_person_age(person):
    person_copy = person.copy()
    person_copy['age'] += 1
    return person_copy


person_one = {
    'name': 'Alex',
    "age": 15
}

print(id(person_one))
new_person = increase_person_age(person_one)
print(person_one['age'])
print(new_person['age'])


def merge_lists_to_dict(car, model):
    a = zip(car, model)
    b = dict(a)
    return b


auto = (merge_lists_to_dict(['Volvo'], ['x5']))
auto2 = (merge_lists_to_dict(['BMW'], ['xc5']))
print(auto)
print(auto2)
