def multiply(a, b):
    return a * b


print(multiply(10, 5))


def mult(a, b): return a*b


def mult(a, b): return a * b


print(mult(10, 5))


def watch(brand):
    return lambda model: f"{brand} {model}"


watch_details = watch('Omega')
watch_info = watch_details('Seamaster')
print(watch_info)


def greeting(greet):
    return lambda name: f"{greet}, {name}!"


morning_greeting = greeting("Good morning")
print(morning_greeting("John"))
evening_greeting = greeting("Good evening")
print(evening_greeting("John"))


def greeting(greet):
    def info(name):
        return f"{greet}, {name}!"
    return info


morning_greeting = greeting("Good morning")
print(morning_greeting("John"))
evening_greeting = greeting("Good evening")
print(evening_greeting("John"))


def watch(brand):
    return lambda model, price: f"{brand} {model} costs {price}"


watch_details = watch('Omega')
watch_det = watch_details("Seamaster", 10000)
print(watch_det)
