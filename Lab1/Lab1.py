import itertools
from prettytable import PrettyTable
import re
print("Калькулятор підтримує такі операції як: Кон'юкція(^)  Диз'юнкція(v)  Заперечення(!) Імплікацію(->) ")

SS1, SS2, SS3 = input("Введіть символічні позначення простих висловлювань (наприклад: x y z): ").split()
formula = input("Введіть логічну формулу (всі символи через пробіл): ")
def impl (a, b):
     return (not a)or b
def calc(expr, values):
    expr = expr.replace("^", " and ")
    expr = expr.replace("v", " or ")
    expr = expr.replace("!", " not ")
    while "->" in expr:
        match = re.search(r"\(([^()]+) -> ([^()]+)\)", expr)
        if match:
            left = match.group(1).strip()
            right = match.group(2).strip()
            new = f"( (not ({left})) or ({right}) )"
            expr = expr[:match.start()] + new + expr[match.end():]
        else:
            left, right = expr.split("->", 1)
            expr = f"( (not ({left.strip()})) or ({right.strip()}) )"
  
    for var, val in values.items():
        expr = expr.replace(var, str(bool(val)))
    return eval(expr)

vars = [SS1, SS2, SS3]

table = PrettyTable()
table.field_names = vars + ["Result"]

try:
    for combo in itertools.product([0, 1], repeat=len(vars)):
        values = dict(zip(vars, combo))
        result = calc(formula, values)
        table.add_row(list(combo) + [int(result)])
except Exception:
    print("‼️ Ви некоректно ввели формулу.")

print("\nФормула:", formula)
print(table)
