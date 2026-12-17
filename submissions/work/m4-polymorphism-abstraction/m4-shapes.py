import math
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        """Return the area of the shape."""

    @abstractmethod
    def perimeter(self) -> float:
        """Return the perimeter of the shape."""

    def describe(self) -> str:
        return (
            f"{self.__class__.__name__}: "
            f"area {round(self.area(), 2)}, perimeter {round(self.perimeter(), 2)}"
        )


class Circle(Shape):
    def __init__(self, radius: float):
        if radius < 0:
            raise ValueError("Radius must be non-negative.")
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius**2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        if width < 0 or height < 0:
            raise ValueError("Width and height must be non-negative.")
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


def total_area(shapes: list[Shape]) -> float:
    return sum(s.area() for s in shapes)


shapes = [Circle(2), Rectangle(3, 4)]
for s in shapes:
    print(s.describe())
print(round(total_area(shapes), 2))
