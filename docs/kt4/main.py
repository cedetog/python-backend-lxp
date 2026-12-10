LOGIN_MESSAGE = "Невозможно изменить логин!"
GRADE_MESSAGE = "Неизвестное свойство grade"


def require_text(value, field):
    if not isinstance(value, str):
        raise TypeError(f"Свойство {field} должно быть строкой.")
    return value


class User:
    count = 0

    def __init__(self, name, login, password, grade):
        if type(grade) is not int or grade <= 0:
            raise ValueError("Рейтинг должен быть положительным целым числом.")
        self.name = name
        self.__login = require_text(login, "login")
        self.password = password
        self.__grade = grade
        type(self).count += 1

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = require_text(value, "name")

    @property
    def login(self):
        return self.__login

    @login.setter
    def login(self, value):
        print(LOGIN_MESSAGE)
        return LOGIN_MESSAGE

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, value):
        self.__password = require_text(value, "password")

    @property
    def grade(self):
        return GRADE_MESSAGE

    @grade.setter
    def grade(self, value):
        print(GRADE_MESSAGE)
        return GRADE_MESSAGE

    def show_info(self):
        print(f"Name: {self.name}, Login: {self.login}")

    def eq(self, other):
        if not isinstance(other, User):
            return NotImplemented
        return self.__grade == other.__grade

    def lt(self, other):
        if not isinstance(other, User):
            return NotImplemented
        return self.__grade < other.__grade

    def gt(self, other):
        if not isinstance(other, User):
            return NotImplemented
        return self.__grade > other.__grade

    __eq__ = eq
    __lt__ = lt
    __gt__ = gt


class SuperUser(User):
    count = 0

    def __init__(self, name, login, password, role, grade):
        self.role = role
        super().__init__(name, login, password, grade)

    @property
    def role(self):
        return self.__role

    @role.setter
    def role(self, value):
        self.__role = require_text(value, "role")

    def show_info(self):
        print(f"Name: {self.name}, Login: {self.login}, Role: {self.role}")


def demonstrate():
    user1 = User("Paul McCartney", "paul", "1234", 3)
    user2 = User("George Harrison", "george", "5678", 2)
    user3 = User("Richard Starkey", "ringo", "8523", 3)
    admin = SuperUser("John Lennon", "john", "0000", "admin", 5)

    user1.show_info()
    admin.show_info()

    print(f"Всего обычных пользователей: {User.count}")
    print(f"Всего супер-пользователей: {SuperUser.count}")

    print(user1 < user2)
    print(admin > user3)
    print(user1 == user3)

    user3.name = "Ringo Starr"
    user1.password = "Pa$$w0rd"
    print(user3.name)
    print(user2.password)
    print(user2.login)

    user2.login = "geo"
    print(user1.grade)
    admin.grade = 10

    admin.role = "moderator"
    admin.show_info()


if __name__ == "__main__":
    demonstrate()
