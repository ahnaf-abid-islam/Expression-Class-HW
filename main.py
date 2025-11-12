class Adder:
    def __init__(self, a, b, c):
        self.num1 = a
        self.num2 = b
        self.num3 = c

    def add(self):
        return self.num1 + self.num2 + self.num3



a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

obj = Adder(a, b, c)

print("The sum is:", obj.add())
