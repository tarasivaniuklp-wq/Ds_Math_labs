try:
    a=list(map(int,input("Введіть множину a: ").split()))
    b=list(map(int,input("Введіть множину b: ").split())) 
    res=a[:]
    res2=[] 
    for j in range(len(b)):
        if b[j] not in res:
            res.append(b[j])
    
    for x in range(len(a)):
        for y in range(len(b)):
            if a[x] == b[y] and a[x] not in res2:
                res2.append(a[x])
    if len(res2)==0:
        print("Результатом перерізу множин є порожня множина")
    mn=set(res)
    mn2=set(res2)
    res.sort()
    res2.sort()
    print("Обєднанням множини a з множиною b є множина: ",mn )
    print("Перетин множин a i b: ", mn2)
    print("Потужність обєднання множин", len(mn))
    print("Потужність перерізу множин", len(mn2))
except Exception:
    print("До множини введено некоректні дані, перезапустіть програму і спробуйте знову ")