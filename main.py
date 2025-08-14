num1 = int(input("a: "))
num2 = int(input("b: "))
class ArithmeticSolver:
    operation_type = "Algebraic"

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def solve_expression(self):
        return ((self.a + self.b)/2) ** 2 - ((self.a - self.b)/2) ** 2

    @classmethod
    def set_operation_type(cls, new_type):
        cls.operation_type = new_type
    @staticmethod
    def display_expression():
        print("Expression: ((a + b)/2)^2 - ((a - b)/2)^2")

if __name__ == "__main__":
    solver = ArithmeticSolver(num1, num2)

    print(f"Operation Type: {ArithmeticSolver.operation_type}")

    result = solver.solve_expression()
    print(f"Result: {result}")

    ArithmeticSolver.set_operation_type("algebraic identity")
    print(f"Updated Operation Type: {ArithmeticSolver.operation_type}")
    print(f"Operation Type: {ArithmeticSolver.operation_type}")
    ArithmeticSolver.display_expression()