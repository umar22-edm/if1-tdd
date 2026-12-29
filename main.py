import math 

def is_perfect_square(input_val):
    if input_val<0:
        return False
    root = math.isqrt(input_val)
    return root*root == input_val

print (is_perfect_square(4))