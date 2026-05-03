import os
import ast
import operator


# message
def messagestart():
    os.system("clear||cls")
    print("==================|")
    print("Program start>>>  |")
    print("==================|")
    print("\n")


def messageend():
    print("\n")
    print("==================|")
    print("<<<Program ended  |")
    print("==================|")


# Scientific functions
ops = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}


def evaluate(expr):
    def eval_node(node):
        if isinstance(node, ast.BinOp):
            return ops[type(node.op)](eval_node(node.left), eval_node(node.right))
        elif isinstance(node, ast.Constant):
            return node.value
        else:
            raise ValueError("Invalid expression")

    tree = ast.parse(expr, mode="eval")
    return eval_node(tree.body)


# functions
def logo():
    print(
        "\033[31m....................................................................\033[0m"
    )
    print(
        "\033[31m..\033[0m\033[34m###\033[0m\033[31m...\033[0m\033[34m##\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m......\033[0m\033[34m###\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m......\033[0m\033[34m##\033[0m\033[31m...\033[0m\033[34m#####\033[m\033[31m...\033[0m\033[34m###\033[0m\033[31m.....\033[0m\033[34m###\033[0m\033[31m...\033[0m"
    )
    print(
        "\033[31m.\033[0m\033[34m#\033[0m\033[31m.....\033[0m\033[34m#\033[0m\033[31m..\033[0m\033[34m#\033[0m\033[31m..\033[0m\033[34m#\033[0m\033[31m.....\033[0m\033[34m#\033[0m\033[31m......\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m.....\033[0m\033[34m#\033[0m\033[31m..\033[0m\033[34m#\033[0m\033[31m....\033[0m\033[34m#\033[0m\033[31m....\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m..\033[0m"
    )
    print(
        "\033[31m.\033[0m\033[34m#\033[0m\033[31m.....\033[0m\033[34m####\033[0m\033[31m..\033[0m\033[34m#\033[0m\033[31m.....\033[0m\033[34m#\033[0m\033[31m......\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m.....\033[0m\033[34m####\033[0m\033[31m....\033[0m\033[34m#\033[0m\033[31m....\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m####\033[0m\033[31m...\033[0m"
    )
    print(
        "\033[31m.\033[0m\033[34m#\033[0m\033[31m.....\033[0m\033[34m#\033[0m\033[31m..\033[0m\033[34m#\033[0m\033[31m..\033[0m\033[34m#\033[0m\033[31m.....\033[0m\033[34m#\033[0m\033[31m......\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m.....\033[0m\033[34m#\033[0m\033[31m..\033[0m\033[34m#\033[0m\033[31m....\033[0m\033[34m#\033[0m\033[31m....\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m\033[34m#\033[0m\033[31m...\033[0m"
    )
    print(
        "\033[34m..###..#..#..####...###....###....####..#..#....#.....###....#...#..\033[0m"
    )
    print(
        "\033[31m....................................................................\033[0m"
    )
    print("\033[33m						     by\033[0m")
    print("\033[32m						     SUSHAN GWACHHA\033[0m")
    print("\n")


def addition():
    print("Addition")
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    c = a + b

    print("\n==>\tAddition of ", a, " and ", b, " is ", c)


def subtraction():
    print("Subtraction")
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    c = a - b

    print("\n==>\tSubtraction of ", a, " and ", b, " is ", c)


def multiplication():
    print("Multiplication")
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    c = a * b

    print("\n==>\tMultiplication of ", a, " and ", b, " is ", c)


def division():
    print("Division")
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    c = a / b

    print("\n==>\tDivision of ", a, " and ", b, " is ", c)


def Quotion():
    print("Quotion")
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    c = a % b

    print("\n==>\tQuotion of ", a, " and ", b, " is ", c)


def experiment():
    print("Experimental")
    # a = int(input("Enter a number: "))
    # func = int(input("Enter arithmetic sign : "))
    # b = int(input("Enter a number: "))

    a, func, b = input().split()
    a = int(a)
    b = int(b)
    c = 0

    if func == "+":
        print("\n==>\t", a + b)

    if func == "-":
        print("\n==>\t", a - b)

    if func == "*":
        print("\n==>\t", a * b)

    if func == "/":
        print("\n==>\t", a / b)

    conti, c = input("[+,-,*,/] + number or (n)").split()

    if conti == "+" or conti == "-" or conti == "*" or conti == "/":
        experiment()

    if conti == "n" or conti == "N":
        exit(0)


# Functions of calculator
def func():
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Quotion")
    print("6. Scientific calculator")
    print("7. Experiment")
    print("99.Exit")


# main
home = 0

while home != 99:
    messagestart()
    logo()
    func()

    try:
        choice = int(input("Enter choice : "))
        print("\n")

        match choice:
            case 1:
                addition()
                input("\nPress Enter to scontinue..\n>")
            case 2:
                subtraction()
                input("\nPress Enter to continue..\n>")
            case 3:
                multiplication()
                input("\nPress Enter to continue..\n>")
            case 4:
                division()
                input("\nPress Enter to continue..\n>")
            case 5:
                Quotion()
                input("\nPress Enter to continue..\n>")
            case 6:
                print("Scientific Calculator\n")
                print("[Eg: 8 * 9 * 9 + 7 - 8 / 8] this function takes any this expression and gives the ans, you can do many expression, but first number(8) and space and operator(+,-,*,/) and space then again another number(9).There must be space between two character(9, -, +, 7, etc.). ([+, -, *, /] are the only operator available right now.)\n")
                expr = input(">> ")
                print(evaluate(expr))
                input("\nPress Enter to continue..\n>")
            case 7:
                experiment()
                input("\nPress Enter to continue..\n>")
            case 99:
                messageend()
                exit(0)
            case _:
                print("Invalid choice!! ")
                input("\nPress Enter to continue..\n>")

                os.system("clear||cls")
                print("\n")

    except ValueError:
        input("\nInvalid input!")
