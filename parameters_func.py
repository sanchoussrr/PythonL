from datetime import date


def mult_by_factor(value, multiplier=5):
    return value * multiplier


print(mult_by_factor(10, 2))
print(mult_by_factor(5))


def get_weekday():
    return date.today().strftime('%A')


def create_new_post(post, weekday=get_weekday()):
    post_copy = post.copy()
    post_copy['created_on_weekday'] = weekday
    return post_copy


initisl_post = {
    'id': 3933,
    'moderator': "Alex"
}
post_with = create_new_post(initisl_post)
print(post_with)


def get_weekday():
    return date.today().strftime('%A')


def create_new_post(post, weekday=get_weekday()):
    post_copy = post.copy()
    post_copy['created_on_weekday'] = weekday
    return post_copy


initisl_post = {
    'id': 3933,
    'moderator': "Alex"
}
post_with = create_new_post(post=initisl_post, weekday='Monday')
print(post_with)


def get_weekday():
    return date.today().strftime('%A')


def create_new_post(post, weekday=get_weekday()):
    post_copy = post.copy()
    post_copy['created_on_weekday'] = weekday
    return post_copy


initisl_post = {
    'id': 3933,
    'moderator': "Alex"
}
post_with = create_new_post(initisl_post)
print(post_with)
