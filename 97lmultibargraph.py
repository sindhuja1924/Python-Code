import pandas as pd
import matplotlib.pyplot as plt

c1=[1200,1400,1500,1600]
c2=[1300,1800,1900,2400]

year=["2000","2010","2020","2030"]
df=pd.DataFrame({"year":year,"Company A":c1,"Company B":c2})
df.plot(kind='bar',color=['red','green'],xlabel='Year',ylabel='Sales',title='Sales Records')
plt.show()
