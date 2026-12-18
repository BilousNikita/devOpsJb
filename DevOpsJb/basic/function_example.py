def calc_lenght_of_pattern(pattern.ref_lenght):
    l = len(pattern)
    if l > ref_lenght:
        print(f"the pattern {pattern} is too long , ref value = {ref_lenght}")
    else:
        print(f"the pattern {pattern} is valid")


return l 


import math

results_1 = math.pow(2,3)
result_2 = math.pow(4,2)
result_pi = math.pi
is_number_1 = math.isnan(123)

string_1 = "hello world"
string_2 = "hi"
string_3 = "Leo Messi"
len_4 = calc_lenght_of_pattern(string_3)

len_1 = calc_lenght_of_pattern(string_1,7)
len_2 = calc_lenght_of_pattern(string_2,5)
