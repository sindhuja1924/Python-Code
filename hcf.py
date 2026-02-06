
def hcf(n1, n2):
    while n2 != 0:  # More efficient condition: loop until n2 is 
        rem = n1 % n2
        n1 = n2
        n2 = rem
    return n1  
