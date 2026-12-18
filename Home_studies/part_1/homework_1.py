print(10 + 5) # int + int 
print("10" + "5") # str + str = strstr
print(10 / 2) # int/int
print(type(10 / 2)) # class? after deviding its always float
print(type(True)) # class bool Always when its True/False!
print("On" * 3) # On*3= OnOnOn
print(7 / 2) # 3.5
print(7 // 2) # find the closest num after deviding = 3 
print(7 % 2) #  1 
print(type("True")) # type str becouse of ""
print(type(5.0)) # type float becouse of .0
print("5" * 2) # "5"*2= 55 
print(5 * 2) # 10

# print("5" + 3) = Error - can only concatenate str (not "int") to str

x = "5"
y = 3

x_as_int = int(x)
y_as_str = str(y)
print(f"{x_as_int + y}")
print(f"{x + y_as_str}")