import math
#1. Задані додатні цілі числа n та r. Побудувати у лексикографічному порядку всі розміщення з повтореннями із r елементів множини {1, 2, …, n}.

def gen_lex_list(n, r):
    a=[1]*r
    result=[a[:]]
    while True:
        k=r-1
        while(k>=0 and a[k]==n):
            k-=1
        if a[k]<n:
            a[k]+=1
        if k<0:
            break
        for i in range(k+1, r):
            a[i]=1
        result.append(a[:])
    return result
    
print("==Завдання 1==")
n = int(input("Введіть n: "))
r = int(input("Введіть r: "))
result=gen_lex_list(n, r)
for x in result:
    print(*x)
print("Всього розміщень: ", len(result))
print()
# 2. Побудувати розклад (x-y)^12
print("==Завдання 2==")
print("(x-y)^12= ")
formul=[]
for k in range(0,12+1):
    binom_coef=math.comb(12,k)*(-1)**k
    part_n=""
    if binom_coef!=1:
        part_n+=f"{binom_coef} "
    if 12-k==0:
        part_n+=f""
    elif 12-k==1:
        part_n+=f"x"
    else:
        part_n+=f"x^{12-k} "
    if k==0:
        part_n+=f""
    elif k==1:
        part_n+=f"y"
    else:        
        part_n+=f"y^{k} "
    formul.append(part_n)

corect_v = " + ".join(formul)
corect_v = corect_v.replace("+ -", "- ")
print(corect_v)