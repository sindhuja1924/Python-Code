import pandas as pd

stu={"Rohit":94,"Kanak":79,"Leila":99,"Popeye":75}

S=pd.Series(stu)
print(S)
print(S.size)
print(S.nbytes)
print(S[S>=80])
