
a = 3 
is_pass = False
if (is_pass== True):
    res = a*a  


else:
    res = a+a

print(f"the results is {res}")

last_name = "Messiiiiii"

if(last_name=="Messi"): # condition by equals 
    print("Messi found ") 

# if(last_name!="Messi"): # condition by equals 

if (not last_name=="Messi"): # condition by equals
    print("Messi not found")


print ('### condition example ###')


num_1 = 141351.5

# # example of multiple if

# if (num_1 % 2 ==0):
#     print("divied by 2 number fond") 
# if  (num_1 % 3 ==0): 
#     print("divied by 3 number fond")
# if (num_1 % 3 ==0): 
#     print("divied by 3 number fond")
    
# # example of multiple if

if (num_1 % 2 ==0):
    print("divied by 2 number fond") 
elif (num_1 % 3 ==0): 
    print("divied by 3 number fond")
elif (num_1 % 3 ==0): 
    print("divied by 3 number fond")
else : 
    print("The number is not dived by any tested number")