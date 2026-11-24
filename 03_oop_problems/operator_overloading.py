import math


# Problem 1 - complex numbers
class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return Complex(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        return Complex(self.real - other.real, self.imag - other.imag)

    def __eq__(self, other):
        if not isinstance(other, Complex):
            return NotImplemented
        return self.real == other.real and self.imag == other.imag

    def __repr__(self):
        sign = "+" if self.imag >= 0 else "-"
        return f"{self.real} {sign} {abs(self.imag)}i"


# Problem 2 - compare people by age
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def __gt__(self, other):
        return self.age > other.age

    def __repr__(self):
        return f"Person({self.name}, {self.age})"


# Problem 4 - dot product with *
class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __mul__(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def __repr__(self):
        return f"Vector({self.x}, {self.y}, {self.z})"


# Problem 5 - the six comparison operators on the radius
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def __lt__(self, other):
        return self.radius < other.radius

    def __le__(self, other):
        return self.radius <= other.radius

    def __gt__(self, other):
        return self.radius > other.radius

    def __ge__(self, other):
        return self.radius >= other.radius

    def __eq__(self, other):
        if not isinstance(other, Circle):
            return NotImplemented
        return self.radius == other.radius

    def __ne__(self, other):
        if not isinstance(other, Circle):
            return NotImplemented
        return self.radius != other.radius

    def __hash__(self):
        # needed because __eq__ is defined
        return hash(self.radius)

    def __repr__(self):
        return f"Circle(r={self.radius})"


# Problem 6 - points compared by distance from the origin
class Point2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def __lt__(self, other):
        return self.distance() < other.distance()

    def __le__(self, other):
        return self.distance() <= other.distance()

    def __gt__(self, other):
        return self.distance() > other.distance()

    def __ge__(self, other):
        return self.distance() >= other.distance()

    def __eq__(self, other):
        if not isinstance(other, Point2D):
            return NotImplemented
        return self.distance() == other.distance()

    def __hash__(self):
        return hash(self.distance())

    def __repr__(self):
        return f"Point2D({self.x}, {self.y})"


# Problem 7 - matrix multiplication
class Matrix:
    def __init__(self, rows):
        self.rows = rows
        self.n_rows = len(rows)
        self.n_cols = len(rows[0]) if rows else 0

    def __mul__(self, other):
        if self.n_cols != other.n_rows:
            raise ValueError(
                f"cannot multiply {self.n_rows}x{self.n_cols} by {other.n_rows}x{other.n_cols}"
            )
        result = []
        for i in range(self.n_rows):
            row = []
            for j in range(other.n_cols):
                row.append(sum(self.rows[i][k] * other.rows[k][j] for k in range(self.n_cols)))
            result.append(row)
        return Matrix(result)

    def __eq__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        return self.rows == other.rows

    def __repr__(self):
        return "\n".join(" ".join(str(v) for v in row) for row in self.rows)


if __name__ == "__main__":
    print(Complex(1, 2) + Complex(3, -1))   # 4 + 1i
    print(Complex(1, 2) - Complex(3, 5))    # -2 - 3i

    alice = Person("Alice", 30, "F")
    bob = Person("Bob", 25, "M")
    print(alice > bob, bob > alice)         # True False

    print(Vector(1, 2, 3) * Vector(4, 5, 6))  # 32

    c1, c2 = Circle(2), Circle(5)
    print(c1 < c2, c1 <= c2, c1 > c2, c1 >= c2, c1 == c2, c1 != c2)

    print(sorted([Point2D(3, 4), Point2D(1, 1), Point2D(0, 2)]))

    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[5, 6], [7, 8]])
    print(a * b)                            # 19 22 / 43 50
