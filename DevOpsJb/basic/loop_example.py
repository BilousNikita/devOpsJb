# 1 digit - start with 0 , end with the digit 
# 2 digits - start with first number , end with second number
# 3 - digits -  start with first number , end with second number , with sterp according the third number 
for count in range(10):
    print("$$ the value of i is " + str(count))
    if count ==2:
        continue 
    print("$$ the new value of i is " + str(count))
    if (count ==3):
        break 

# for loop
num = 1  
counter = 25
while counter != 0:
    print("$$ " + str(num))
    result  = num % 5
    if result ==6 :
        break
    num +=1 # as num= num+1 
    counter -= 1