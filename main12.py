#Initial values
a = int(input("Enter your value: "))
b = int(input("Enter your value: "))
c = int(input("Enter your value: "))

print(f"Before swapping: a={a}, b={b}, c={c}")

a,b,c = c,a,b

#Swap the values: a gets c's value, b gets a's value, and c gets b's value a, b, c = c, a, b
print(f"After swapping: a={a}, b={b}, c={c}")
