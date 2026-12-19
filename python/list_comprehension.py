x= int(input("enter the nuber"))
y= int(input("enter the nuber"))
z= int(input("enter the nuber"))
n= int(input("enter the nuber"))

# by simple loops
result = []

for i in range(x + 1):
    for j in range(y + 1):
        for k in range(z + 1):
            if i + j + k != n:
                result.append([i, j, k])

print(result)
# syntax variable = [expression for item in iterable]
#by list _comprehion method 
x= int(input("enter the nuber:"))
y= int(input("enter the nuber:"))
z= int(input("enter the nuber:"))
n= int(input("enter the nuber:"))

result = [[i,j,k] 
          for i in range(x+1)
          for j in range(y+1)
          for k in range(z+1)
          if i+j+k != n]

print(result)