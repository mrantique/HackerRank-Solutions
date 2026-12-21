n = int(input("Enter the number of element you want in your list: "))
arr = list(map(int,input("Enter the element: ").split()))

if len(arr) == n:
    # use set() is function python build-in for eleminate the repetetion 
    set_arr = set(arr)
    print(set_arr)


    # sorted() use for to sort the array 
    arr_sort = sorted(set_arr)

    # use negative indexing for pick the element
    print(arr_sort[-2])