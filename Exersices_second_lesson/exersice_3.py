# Finding in which age group person
age_as_int = int(input("Enter your age: "))
if age_as_int >= 0 and age_as_int <= 18:
    print("child")
elif age_as_int >=19 and age_as_int <=60:
    print("adult")
elif age_as_int >=61 and age_as_int <=120:
    print("senior")
else:
    print("invalid/age is out of range")