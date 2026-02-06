def AMcount():
    f=open('DolliesundertheDoily.txt','r')
    data=f.read()
    print(data)
    cntA=0
    cntM=0

    for ch in data:
        if ch in ['a','A']:
            cntA+=1
        elif ch in ['m','M']:
            cntM+=1
    print("A occurs ",cntA," times.")
    print("M occurs ",cntM," times.")
    


AMcount()
        
        
        
