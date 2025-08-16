print()
print("=============================================")
print()
print("\t\t\t\tUPPER-RIGHT")

pr1="*"
max_w = 5

for i in range(max_w, 0, -1):
    spaces = (max_w - i) * 2
    print(' ' * spaces, end=' ')
    print(' '.join([pr1] * i))

print()
print("=============================================")
print()
print("\t\t\t\tUPPER-LEFT")

print()

pr2 = "*"

for i in range(max_w, 0, -1):
    print(' '.join([pr2] * i))

print()
print("=============================================")
print()

print("\t\t\t\tLOWER-RIGHT")

pr3 = "*"
max_width = 5

for i in range(1, max_width + 1):
    print("  " * (max_width - i), end=' ')
    for j in range(i):
        print(pr3, end=' ')
    print()

print()
print("=============================================")
print()

print("\t\t\t\tLOWER-LEFT")

print()
pr4 = "*"

for i in range(5):
    for j in range(1, i + 1):
       print(pr4, end=' ')
    print(pr4)

print()
print("=============================================")
print()
print("\t\t\t\tPYRAMID")

print()
print("=============================================")
print()