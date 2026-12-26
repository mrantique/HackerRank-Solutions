'''
what to acheive :
---Input (stdin)
        3
    Krishna 67 68 69
    Arjun 70 98 63
    Malika 52 56 60
    Malika
-- output :
    56.00    
'''


n = int(input())
student_marks = {} # make an empty dic for store the value 

for _ in range(n):
    name, *line = input().split() # *line here we do the unpacking
    scores = list(map(float, line)) # converted this line to float
    student_marks[name] = scores

query_name = input()

# function that return the avg of the specific student to two decimal point


def return_avg(name):
    total = 0
    score = student_marks[name]
    for i in score:
        total += i 
    avg = total / len(score)

    return f"{avg:.2f}"

# calling the function and printinig it to get the av
print(return_avg(query_name))
    
