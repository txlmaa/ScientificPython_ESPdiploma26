# ============================================================
# Author: Telma Contreras
# Exercise 2: Create your own class for complex numbers.
# Make sure all the arithmetic operations work and that you can print it.
# ============================================================

class Complex:
        
    def __init__(self, real=0, imag=0):
        self.real = real
        self.imag = imag

    def __str__(self):
        if self.imag < 0:
            return "{0} - {1}i".format(self.real, -self.imag)
            
        return "{0} + {1}i".format(self.real, self.imag)

    def __add__(self, other):
        real = self.real + other.real
        imag = self.imag + other.imag
        return Complex(real, imag)

    def __sub__(self, other):
        real = self.real - other.real
        imag = self.imag - other.imag
        return Complex(real, imag)

    def __mul__(self, other):
        real = self.real * other.real - self.imag * other.imag
        imag = self.real * other.imag + self.imag * other.real
        return Complex(real, imag)

    def __truediv__(self, other):
        denominator = other.real**2 + other.imag**2

        real = (self.real * other.real +
                self.imag * other.imag) / denominator

        imag = (self.imag * other.real -
                self.real * other.imag) / denominator

        return Complex(real, imag)

z1 = Complex(2, 3)
z2 = Complex(4, -1)

print("z1 =", z1)
print("z2 =", z2)
print("Sum:", z1 + z2)
print("Difference:", z1 - z2)
print("Product:", z1 * z2)
print("Division:", z1 / z2)
