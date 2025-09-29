import itertools

def impl(p, q):
    return (not p) or q

def formula(x, y, z):
    return impl(impl(x, impl(y, z)), impl((x and y), z))

print("x y z | F")
for x, y, z in itertools.product([False, True], repeat=3):
    print(x, y, z, "|", formula(x, y, z))