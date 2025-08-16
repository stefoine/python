print()
print("=============================================")

for i in range(6):
    for j in range(1, i + 1):
        print(i, end='')
    print()

print()
print("=============================================")
print()

String = (input("Input a Word: "))
print("\nSpell: " + String)
for char in String:
    print(char)

word_index = String[0::2]
print("\nSpell(even numbers): " + word_index)

print()
print("=============================================")
print()

list1 = [10, 20, 25, 30, 35]
print("List 1: " , list1)
list2 = [40, 45, 60, 75, 90]
print("List 2: " , list2)

mergedList = []

for i in range(len(list1)):
    mergedList.append(list1[i] + list2[i])
print("\nMerged List: ", mergedList)

print()
print("=============================================")
print()
