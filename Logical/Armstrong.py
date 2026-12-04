number = 372
temp = number
sum = 0
while number!=0:
    rem = number%10
    sum+=(pow(rem,3))
    number=number//10

if sum==temp:
    print("armstrong")
else:
    print("Not armstrong")
    
    
# find all 3 digit armstrong numbers