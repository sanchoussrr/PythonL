print('Hello '.__add__('World'))
print('Hello' + ' ' + 'World')

name = "Alex"
surname = 'Boziyev'
print(name + ' ' + surname)
print(name.__add__(' ').__add__(surname))

alex = 'alex'
sur = ' boz'
age = 20
print(f"{alex}{sur} is {age} years old")

my_name = 'Alex'
my_hobby = 'programming'
time = 23_00
print(f"My name is {my_name}, I like {my_hobby} and it's {time} now")

my_name = 'Alex'
my_hobby = 'programming'
time = 12
info = (my_name + '' + 'like ' + my_hobby +
        '' + "at" + str(time) + '' + "o'clock")
print(info)

my_name = 'Alex'
my_hobby = 'programming'
time = 12
info = f"{my_name} like {my_hobby} at {str(time)} o'clock"
print(info)

brand_watch = 'Maurice Lacroix'
model_watch = 'Les Classiques Chronographe Phases de Lune'
price_watch = 3000
currency_watch = 'USD'
info_about_watch = f"{str(brand_watch.title())} {str('which model is').title()} {str(model_watch.title())} {str('costs'.title())} {price_watch} {str(currency_watch.title())}"
print(info_about_watch)
