nums =  [4,6,7,2123,0,78,98]

for num in nums: 
    if num ==0:
        print("zero found no action needed")
    else:
        print(num)
        num_new = num *10
        print(num_new)

l = len(nums)
nums.append(23) # adding value to list  always at the end of the list
nums.insert(3,43434) # adding object at dedicated position into list

object_to_find = 7
if (nums.count[object_to_find]>0):
    index = nums.index[4444]
    print(index)


print("end")