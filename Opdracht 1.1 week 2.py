for i in range(5):
    print("*****")
print()
for i in range(1, 6):
    print("*" * i)
print()
for i in range(1, 6):
    print("*" * i)

print()

for i in range(5):
    print("12345")
print()
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()
print()
for i in range(1, 6):
    dots = "." * (5 - i)
    numbers = "".join(str(j) for j in range(1, i + 1))
    print(f"{dots}{numbers}")