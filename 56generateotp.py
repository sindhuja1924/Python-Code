#56generateOTP

import random
def generateotp():
    
    otp=[]
    i=0

    while i < 4:
        digit = random.randint(0,9)
        if digit not in otp:
            otp.append(digit)
            i+=1
    return otp

otp = generateotp()

print("Your otp is:",end=' ')
for d in otp:
        print(d,end=' ') #iterateselementsofotparraygeneratedbyfunction
        
