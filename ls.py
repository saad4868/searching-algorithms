def linearsearch(lst, search):
    for i in range(len(lst)):
        if lst[i] == search:
            print("Found at index", i)
            return

    print("Not Found")


n = int(input("How many elements? "))

lst = []

for i in range(n):
    value = int(input("Enter element: "))
    lst.append(value)

search = int(input("Enter value to search: "))

linearsearch(lst, search)