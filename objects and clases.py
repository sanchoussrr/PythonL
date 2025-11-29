class Car:
    def move(self):
        print("Car is moving")

    def stop(self):
        print("Car has stopped")


my_car = Car()

my_car.move()
my_car.stop()


class Bike:
    def move(go):
        print("Bike is moving")

    def stop(go):
        print("Bike has stopped")


my_bike = Bike()
my_bike.move()
my_bike.stop()


class Car:
    def move(self):
        print("Car is moving")

    def stop(self):
        print("Car has stopped")


my_car = Car()

my_car.move()
my_car.stop()

print(my_car.__dict__)
my_second_car = Car()
print(id(my_car), id(my_second_car))


class Car:
    def move(self):
        print("Car is moving")

    def stop(self):
        print("Car has stopped")


my_car = Car()

Car.move(my_car)


class Comment:
    def __init__(self, text):
        self.text = text
        self.votes_qty = 0

    def upvote(self):
        self.votes_qty += 1


first_comment = Comment('First Comment')


class Watch:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def info_details(self, pos):
        for i in range(pos):
            print(
                f"Brand: {self.brand}, Model: {self.model}, Price: {self.price}")

    def price_details(self, tax):
        if self.price - tax < 1000:
            print(f"The {self.brand} ({self.model}) is not expensive")
        else:
            print(f"The {self.brand} ({self.model}) is expensive")


w1 = Watch('Maurice Lacroix', 'Aikon', 1000)
w2 = Watch('Rolex', 'Daytona', 2000)
w3 = Watch('Casio', 'G-Shock', 500)
w4 = Watch('Seiko', '5', 300)
w5 = Watch('Omega', 'Speedmaster', 5000)
w6 = Watch('Tag Heuer', 'Carrera', 1500)
w7 = Watch('Longines', 'Master', 1200)
w8 = Watch('Tissot', 'Le Locle', 800)
w9 = Watch('Fossil', 'Gen 5', 250)
w10 = Watch('Citizen', 'Eco-Drive', 600)

w1.info_details(1)
w2.info_details(1)
w3.info_details(1)
w4.info_details(1)
w5.info_details(1)
w6.info_details(1)
w7.info_details(1)
w8.info_details(1)
w9.info_details(1)
w10.info_details(1)

w1.price_details(1)
w2.price_details(1)
w3.price_details(1)
w4.price_details(1)
w5.price_details(1)
w6.price_details(1)
w7.price_details(1)
w8.price_details(1)
w9.price_details(1)
w10.price_details(1)


class Watch:
    pass


w1 = Watch()
w1.brand = 'Rolex'
w1.model = 'Daytona'
w1.price = 250

w2 = Watch()
w2.brand = 'Omega'
w2.model = 'Seamaster'
w2.price = 200

print(w1.brand)
print(f"{w1.brand}{w1.model}{w1.price}")
print(f"{w2.brand}{w2.model}{w2.price}")


class Person:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def person_details(self, forma):
        for i in range(forma):
            print(f"name: {self.name}, surname: {self.surname}")


p1 = Person('Alex', 'Boziyev-Rakovskyy')
p2 = Person("Roman", "Petrysyn")

p1.person_details(1)
p2.person_details(1)


class Car:
    def __init__(self, brand, model, price, year_of_production):
        self.brand = brand
        self.model = model
        self.price = price
        self.year_of_production = year_of_production

    def info(self, info_about_positions):
        for i in range(info_about_positions):
            print(
                f"Brand: {self.brand}, Model: {self.brand}, Price: {self.price}, Year_of_production: {self.year_of_production} ")


c1 = Car('Volkswagen', 'Golf', 20000, 2020)
c2 = Car('Audi', 'A4', 30000, 2021)
c3 = Car('BMW', 'X5', 50000, 2022)
c4 = Car('Mercedes', 'C-Class', 40000, 2023)

c1.info(1)
c2.info(1)
c3.info(1)
c4.info(1)


class Comment:
    def __init__(self, text):
        self.text = text
        self.votes_qty = 0

    def upvote(self, qty):
        self.votes_qty += qty


my_comment = Comment('First Comment')
print(my_comment.text)
print(my_comment.votes_qty)

my_comment.upvote(5)
print(my_comment.votes_qty)

my_comment.upvote(51.001)
print(my_comment.votes_qty)


class Comment:
    def __init__(self, text):
        self.text = text
        self.votes_qty = 0

    def upvote(self, qty):
        self.votes_qty += qty


my_comment = Comment('First Comment')
my_comment.upvote = 10
# my_comment.upvote()

second_comment = Comment('Second Comment')
second_comment.upvote(5)
print(second_comment.votes_qty)


class Comment:
    def __init__(self, text):
        self.text = text
        self.votes_qty = 0

    def upvote(self, qty):
        self.votes_qty += qty

    def reset_votes(self):
        self.votes_qty = 0


my_comment = Comment('First Comment')
my_comment.upvote(10)

my_comment.reset_votes()
print(my_comment.reset_votes())


class Image:
    def __init__(self, resulution, title, extension):
        self.resulution = resulution
        self.title = title
        self.extension = extension

    def resize(self, new_photo):
        self.resulution = new_photo

    def formation(self, pos):
        for i in range(pos):
            print(
                f"Resolution: {self.resulution}, Title: {self.title}, Extension: {self.extension}")


photo1 = Image('1920x1880', 'Mona Lisa', 'jpg')
photo1.resize('4000x5678')

photo2 = Image(
    '6790x7856', 'Brunello Costo De Daniello Grudano Toreko Di Conctantonelliko Denaga Costanavareniko Tenasorintorensia ', 'wbep')
photo2.resize('8900x4566')

photo1.formation(1)
photo2.formation(1)


class Image:
    def __init__(self, resulution, title, extension):
        self.resulution = resulution
        self.title = title
        self.extension = extension

    def resize(self, new_photo):
        self.resulution = new_photo

    def formation(self, pos):
        for i in range(pos):
            print(
                f"Resolution: {self.resulution}, Title: {self.title}, Extension: {self.extension}")


photo1 = Image('1920x1880', 'Mona Lisa', 'jpg')
photo1.resize('4000x5678')

photo2 = Image(
    '6790x7856', 'Brunello Costo De Daniello Grudano Toreko Di Conctantonelliko Denaga Costanavareniko Tenasorintorensia ', 'wbep')
photo2.resize('8900x4566')

photo1.formation(1)
photo2.formation(1)


class Comment:
    def __init__(self, text):
        self.text = text

    @staticmethod
    def merge(first, second):
        return f"{first} {second}"


my_comment = Comment('My comment')
m_1 = Comment.merge('Great', 'Exelent')
print(m_1)
m_2 = my_comment.merge('Bad', 'awfull')
print(m_2)


class Comment:
    total_comments = 0

    def __init__(self, text):
        self.text = text
        self.votes_qty = 0
        Comment.total_comments += 1


first_comment = Comment('First Comment')

print(Comment.total_comments)

second_comment = Comment('Second Comment')

print(Comment.total_comments)

first_comment.total_comments = 10

print(Comment.total_comments)
print(first_comment.total_comments)


class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email


class AdminUser(User):
    def __init__(self, username, email, role):
        super().__init__(username, email)
        self.role = role
        self.is_admin = True


my_admin = AdminUser('admin123', 'example@gmail.com', 'superuser')
print(my_admin)
print(type(my_admin))
print(isinstance(my_admin, AdminUser))
print(isinstance(my_admin, User))
print(isinstance(my_admin, object))

print(my_admin.__dict__)

my_user = User('bob', 'bob@gmail.com')
print(my_user.__dict__)

print(User.__subclasses__())
print(object.__subclasses__())


class User:
    def __init__(self, username: str, email: str):
        self.username = username
        self.email = email


class Post:
    def __init__(self, title: str, content: str, author: User):
        self.title = title
        self.content = content
        self.author = author


class Forum:
    def __init__(self):
        self.users = []
        self.posts = []

    def register_user(self, username: str, email: str):
        user = User(username, email)
        self.users.append(user)
        return user

    def create_post(self, title: str, content: str, author: User):
        post = Post(title, content, author)
        self.posts.append(post)
        return post

    def find_user_by_username(self, username: str):
        for user in self.users:
            if user.username == username:
                return user

    def find_user_by_email(self, email: str):
        for user in self.users:
            if user.email == email:
                return user

    def find_posts_by_author(self, author: User):
        found_posts = []
        for post in self.posts:
            if post.author == author:
                found_posts.append(post)
            return found_posts


forum = Forum()

alex = forum.register_user('alex', 'b@gmail.com')
bob = forum.register_user('bob', 'a@gmail.com')

print(forum.users)

forum.create_post('Hello World', 'This is my first post!', bob)


# print(forum.posts[0].title)
# print(forum.posts[0].content)
# print(forum.posts[0].author.username)
# print(forum.posts[0].author.email)

print(forum.find_user_by_username('alex').email)

forum.create_post('Hello', 'This is my first post!', bob)


found_posts = forum.find_posts_by_author(bob)
found_posts_titles = [post.title for post in found_posts]
print(found_posts_titles)

user_email = 'a@gmail.com'
found_user = forum.find_user_by_email(user_email)
if found_user:
    print(forum.find_posts_by_author(found_user))
else:
    print(f"User with email {user_email} not found")
