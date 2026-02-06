import matplotlib.pyplot as plt

c1=[1200,1400,1500,1600]
c2=[1300,1800,1900,2400]

year=["2000","2010","2020","2030"]

plt.plot(year,c1,color='red',label='company A')
plt.plot(year,c2,color='blue',label='company B')
plt.title('LineGraph')
plt.ylabel('Sales')
plt.xlabel('Year')
plt.legend(loc="upper right")
plt.show()
