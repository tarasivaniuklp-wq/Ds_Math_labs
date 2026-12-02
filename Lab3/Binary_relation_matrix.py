# Введення двох множин
A=list(map(int, input("Введіть множину A: ").split()))
B=list(map(int, input("Введіть множину B: ").split()))
#Масиви для запису результатів
dp=[[0]*len(B) for _ in range(len(A))]
print(dp)
dp1=[0]*len(A)
dp2=[]
# Знаходження відношення згідно з умовою
for i in range(len(A)):
    for j in range(len(B)):
        if ((A[i]+B[j])+1)>3:
            dp[i][j]=1
#Друкування у вигляді матриці
for x in range(len(dp)):
    for y in range(len(dp[x])):
        print(dp[x][y],end=' ')
    print()

if len(A) == len(B):
    #Перевірка на рекурсивність
    for i in range(len(A)):
        if dp[i][i]==1:
            dp1[i]=1
    if sum(dp1)==len(A):
        print("Відношення рекурсивне")
    elif sum(dp1)==0:
        print("Відношення антирекурсивне")
    else:
        print("Відношення арекурсивне")
        #Перевірка на симетрію
    sym=True
    antsym=True
    asym=True
    for i in range(len(A)):
        for j in range(len(B)):
                if dp[i][j] != dp[j][i]:
                    sym=False
                if dp[i][j] == dp[j][i]==1 and i!=j:
                    antsym=False
                if dp[i][i] == 1 or dp[i][j] == dp[j][i]==1:
                    asym=False
    if sym:
        print("Відношення симетричне")
    elif antsym:
        print("Відношення антисиметричне")
    elif asym:
        print("Відношення асиметричне")
    else:
        print("Відношення не має жодної з цих ознак (асиметрія, симетрія, антисиметрія)")
    #Перевірка на транзитивність
    trans=True
    anttrans=True
    for i in range(len(A)):
        for j in range(len(A)):
            for k in range(len(A)):
                if i != j and  j != k and i!=k:
                    if dp[i][j] == 1 and dp[j][k] == 1:
                        if dp[i][k] != 1:
                            trans = False
                        if dp[i][k] == 1:
                            anttrans = False
    if trans:
        print("Відношення транзитивне")
    elif anttrans:
        print("Відношення антитранзитивне")
    elif not trans and not anttrans:
        print("Відношення атранзитивне")
    else:
        print("Відношення ні транзитивне, ні антитранзитивне, ні атранзитивне")
else:
    print("Перевірити тип відношення можна тільки для кв. матриці відношення")