
disk_usage = 75
is_prod = True

if disk_usage > 60 and is_prod:
    print("ALERT: prod disk is filling up")


a = 10

print(a > 5 and a < 20) # True
print(a > 50 or a == 10) # True
print(not a == 10) # False
print(a % 2 == 0 and a % 3 == 0) # False