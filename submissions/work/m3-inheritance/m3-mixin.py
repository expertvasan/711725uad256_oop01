
class DescribeMixin:

    def describe(self):
        attributes = ", ".join(
            f"{key}={repr(value)}"
            for key, value in vars(self).items()
        )

        return f"{self.__class__.__name__}({attributes})"


class Point(DescribeMixin):
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Person:
    pass


class Student(Person, DescribeMixin):
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


print(Point(2, 3).describe())
print(Student("Asha", 91).describe())
