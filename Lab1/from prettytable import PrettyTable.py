import itertools
from prettytable import PrettyTable


SS1, SS2, SS3 = input("Введіть символічні позначення простих висловлювань (наприклад: p q r): ").split()
formula = input("Введіть логічну формулу (всі символи через пробіл): ")

def calc(expr, values):
   
    expr = expr.replace("^", " and ")
    expr = expr.replace("v", " or ")
    expr = expr.replace("∨", " or ")
    expr = expr.replace("!", " not ")

    
    while "->" in expr:
        left, right = expr.split("->", 1)
        expr = f"( not ({left.strip()}) or ({right.strip()}) )"

    
    while "<->" in expr:
        left, right = expr.split("<->", 1)
        expr = f"((( not ({left.strip()}) or ({right.strip()})) and ( not ({right.strip()}) or ({left.strip()}))))"

    
    for var, val in values.items():
        expr = expr.replace(var, str(bool(val)))

    return eval(expr)


vars = [SS1, SS2, SS3]


table = PrettyTable()
table.field_names = vars + ["Result"]


for combo in itertools.product([0, 1], repeat=len(vars)):
    values = dict(zip(vars, combo))   
    result = calc(formula, values)
    table.add_row(list(combo) + [int(result)])

print("\nФормула:", formula)
print(table)
