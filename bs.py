def binaryserach(list,search):
    low=0;
    high=len(list)-1
    while(low<=high):
        middle=(low+high)//2
        if list[middle]==search:
            print("Found it")
            return
        elif list[middle] < search:
            low=middle+1
        else:
            high=middle-1
    print('Not Found')
n = int(input("How many elements? "))

list = []

for i in range(n):
    value = int(input("Enter element: "))
    list.append(value)
list.sort()
print("Sorted Values")
for i in list:
    print(i)

search = int(input("Enter value to search: "))
binaryserach(list,search)