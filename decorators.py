def deracator_funk(original_fn):
    def wrapper_fn():
        result = original_fn()

        return result

    return wrapper_fn


@deracator_funk
def my_function():
    print('This is function')


my_function()


def deracator_funk(original_fn):
    def wrapper_fn(*args, **kwargs):
        print('Hello, then')
        result = original_fn(*args, **kwargs)
        print('Hello, then')
        return result

    return wrapper_fn


@deracator_funk
def my_function(a, b):
    print('This is function')
    return (a, b)


result = my_function(100, 50)
print(result)


def deracator_funk(original_fn):
    def wrapper_fn(*args, **kwargs):
        print('Hello, then')
        result = original_fn(*args, **kwargs)
        print('Hello, then')
        return result

    return wrapper_fn


@deracator_funk
def my_function(a, b):
    print('This is function')
    return (a, b)


result = my_function(100, 50)
print(result)


def log_function_call(fn):
    def wrapper(*args, **kwargs):
        print(f"Function name is {fn.__name__}")
        print(f"Function arguments are {args}, {kwargs}")
        result = fn(*args, *kwargs)
        print(f"Function result: {result}")
        return result

    return wrapper


@log_function_call
def mult(a, b):
    return a * b


mult(67884, 932834)

print("")


@log_function_call
def sum(a, b):
    return a + b


sum(9384498298349, 9328492384)


def validate_args(fn):
    def wrapper(*args, **kwargs):
        for arg in [*args, *kwargs.values()]:
            if not isinstance(arg, int) and not isinstance(arg, float):
                raise ValueError(
                    f"Type of the {arg} is {type(arg)}, all arguments needs to be int or float")
        result = fn(*args, **kwargs)
        return result

    return wrapper


@validate_args
def sum_nums(a, b):
    return a + b


try:
    print(sum_nums(7, 2))
    print(sum_nums(0.0990, 9.0089))
    print(sum_nums(a=0.0990, b='9.0089'))
except ValueError as e:
    print(e)


def is_user_authenficated():
    return True


def check_user_auth(fn):
    def wrapper(*args, **kwargs):
        if is_user_authenficated():
            print('User is authentificated')
        else:

            raise Exception('User is not authentificated')
        return fn(*args, **kwargs)

    return wrapper


@check_user_auth
def do_sensitive_job():
    print('Results of some sensitives tasks')


try:
    do_sensitive_job()
except Exception as e:
    print(e)
