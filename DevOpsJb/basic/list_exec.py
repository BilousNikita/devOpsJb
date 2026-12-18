# 1. getting list of cities find the longest city
# e,g ["London","Lod","Rome","Barcelona"] - > Barcelona

# 2. getting list of numbers will find the summery of positive and negative numbers at diffrent variables
# [23,56,-22,-55,511]

# 3. getting list of numbers - 
# [12,45,76,0,9,87,422]
# return
# 3.1 the multiple of them until we got 0 
# 3.2 the multiple of them without 0 

# ex.1 --> 
# cities = ["London","Lod","Rome","Barcelona"]

# longest = cities[0] # which city you wanna compare?
# for city in cities:
#     if len(city) > len(longest): # what we compare?
#         longest = city # if city longer?
# print(longest)

# ex.2 --> 
# nums = [23,56,-22,-55,511]
# positive_sum = 0
# negative_sum = 0

# for num in nums: 
#     if num == 0: 
#         print("zero found no action needd")
#     elif num > 0:
#         positive_sum += num
#     else: 
#         negative_sum += num

# print("sum of positive numbers:", positive_sum)
# print("sum of negative numbers:", negative_sum)


# 3.1 -->
# nums = [12,45,76,0,9,87,422]
# product = 1
# for num in nums:
#     if num == 0:
#      break
#     elif num > 0:
#        product *= num
# print(product)
# print("The end of the cycle")


# ex.3.2 -->
# nums = [12,45,76,0,9,87,422]
# product = 1
# for num in nums:
#     if num == 0:
#      continue
#     elif num > 0:
#        product *= num
# print(product)
# print("The end of the cycle")