"""
STDIN       Function
-----       --------
AABCAAADA   s = 'AABCAAADA'
3           k = 3

Output --- 
AB
CA
AD
"""


def merge_the_tools(string, k):
    for i in range(0, len(string), k): # for i in range(start, stop, step )
        sub = string[i:i+k]             # string slicing 

        result = ""

        for char in sub:
            if char not in result:
                result += char

        print(result)


if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)