a = 10
b = 20

print("initial values are:")
print("a = ", a)
print("b = ", b)

a = a ^ b
b = a ^ b
a = a ^ b

print("I performed these operations on the values:")
print("a = a XOR b")
print("b = a XOR b")
print("a = a XOR b")
print("And now the values of each variable is:")
print("a = ", a)
print("b = ", b)

print("Can anyone guess what happened?")
