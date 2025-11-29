from sys import getsizeof
nums = [1, -2, 3, -4, 5]
absolute_nums = []
for num in nums:
    absolute_nums.append(abs(num))
print(absolute_nums)
print(nums)

nums = [1, -2, 3, -4, 5]

absolute_nums = [abs(num) for num in nums]

print(absolute_nums)

print(nums)

nums = [1, -2, 3, -4, 5]

absolute_nums = []

for num in nums:
    if num > 0:
        absolute_nums.append(num)

print(absolute_nums)
print(nums)

nums = [1, -2, 3, -4, 5]

absolute_nums = [num for num in nums if num > 0]


print(absolute_nums)
print(nums)

my_set = {1, 2, 15}
new_set = {val * val for val in my_set}

print(new_set)

my_scores = {
    'math': 90,
    'english': 85,
    'science': 95
}

scores = {}

for key, value in my_scores.items():
    scores[key] = value * 10

print(scores)

my_scores = {
    'math': 90,
    'english': 85,
    'science': 95
}

scores = {k: v * 10 for k, v in my_scores.items()}

print(scores)

my_scores = [10, 7, 14]
# my_scores = {
# 'math': 90,
# 'english': 85,
# 'science': 95
# }

scores = {k: v for k, v in enumerate(my_scores)}
print(scores)

my_watch = {
    'brand': 'Apple',
    'model': 'Watch Series 7',
    'color': 'Black',
}
new_watch = {k: v.upper() for k, v in my_watch.items()}
print(new_watch)

# List Comprehension
watch = ['Rolex', 'Casio', 'Seiko', 'Tag', 'Omega',
         'Longines', 'Tissot', 'Fossil', 'Citizen', 'Casio']
new_watch = [elem for elem in watch if len(elem) > 3]
print(new_watch)

# List Comprehension
watch = ['Rolex', 'Casio', 'Seiko', 'Tag', 'Omega',
         'Longines', 'Tissot', 'Fossil', 'Citizen', 'Casio']
new_watch = [elem for elem in watch if len(elem) > 3]
print(new_watch)

nums = (3, 5, 10)
squares = (num * num for num in nums)
print(type(squares))

squares = (num * num for num in range(6))
print(squares)
print(type(squares))

for num in squares:
    print(num)

nums = [3, 5, 6, 7, 8]
gen = (num * num for num in nums)
squares = list(gen)
print(squares)


squares_gen = (num * num for num in range(1000000))
print(getsizeof(squares_gen))

print(type(squares_gen))

squares_linn = [num * num for num in range(1000000)]
print(getsizeof(squares_linn))


squares_gen = (num * num for num in range(10000))
print(getsizeof(squares_gen))

print(type(squares_gen))

for elem in squares_gen:
    print(elem)
    if elem == 100:
        break

squares_linn = [num * num for num in range(100000)]
print(getsizeof(squares_linn))
