
# HackerRank: Lists
#
# Task:
# Initialize an empty list and perform N commands
# according to the input provided.
#
# Commands:
#
# 1. insert i e
#    Insert integer e at index i.
#
# 2. print
#    Print the current list.
#
# 3. remove e
#    Remove the first occurrence of integer e.
#
# 4. append e
#    Add integer e to the end of the list.
#
# 5. sort
#    Sort the list in ascending order.
#
# 6. pop
#    Remove the last element from the list.
#
# 7. reverse
#    Reverse the order of elements in the list.
#
# Approach:
# - Create an empty list.
# - Read the number of commands N.
# - Iterate N times using a for loop.
# - Read each command and split it into parts.
# - Identify the command using conditional statements.
# - Perform the corresponding list operation.
# - Print the list whenever the print command is given.



if __name__ == '__main__':
    my_list = []
    N = int(input())

    for _ in range(N):
        X = input().split()

        if X[0] == "insert":
            my_list.insert(int(X[1]), int(X[2]))

        elif X[0] == "print":
            print(my_list)

        elif X[0] == "remove":
            my_list.remove(int(X[1]))

        elif X[0] == "append":
            my_list.append(int(X[1]))

        elif X[0] == "sort":
            my_list.sort()

        elif X[0] == "pop":
            my_list.pop()

        elif X[0] == "reverse":
            my_list.reverse()
