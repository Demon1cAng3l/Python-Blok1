i = 0
while i < 5:
    print("*****")
    i += 1
print()
i = 1
while i <= 5:
    print("*" * i)
    i += 1
print()
i = 1
while i <= 5:
    print("*" * i)
    i += 1
print()

i = 0
while i < 5:
    print("12345")
    i += 1

print()


i = 1
while i <= 5:
    j = 1
    while j <= i:
        print(j, end="")
        j += 1
    print()
    i += 1

print()  


i = 1
while i <= 5:
    dots = "." * (5 - i)
    numbers = ""
    j = 1
    while j <= i:
        numbers += str(j)
        j += 1
    print(f"{dots}{numbers}")
    i += 1