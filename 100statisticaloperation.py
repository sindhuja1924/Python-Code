import pandas as pd
import matplotlib.pyplot as plt

c1=[1200,1400,1500,1600]
c2=[1300,1800,1900,2400]
c3=[1400,1700,1900,2600]


year=["2000","2010","2020","2030"]
df=pd.DataFrame({"year":year,"Company A":c1,"Company B":c2,"Company C":c3})
print(df)
print(df.describe())
