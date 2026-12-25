# №1:

spisok = [14, 28, 42, 56, 115, 193]
Var = 1

# A:

def f(x):
   return x * (5 + Var)

a = list(map(f, spisok))

print(a)

# B:

b = list(map(lambda x: x*(5 + Var), spisok))
print(b)



# №2:

a = [4, 2, 6, 1]
b = [2, 0, 1, 8]

x = list(map(lambda a, b: a * b, a, b))
print(x)


# №3:

ab = [1, 4, 3, 5, 6, 7, 8, 9]
g = list(map(lambda x: x * Var, ab))

t = list(filter(lambda x: x%2 == 0, g))
y = list(filter(lambda x: x%2 != 0, g))

print(t)
print(y)



# №4:
t = ["15", "35","45", "66", "91"]

a = list(map(lambda x: int(x) // (2 + Var), t))
b = list(map(lambda x: int(x) / (2 + Var), t))

print("a:", a)
print("b:", b)

