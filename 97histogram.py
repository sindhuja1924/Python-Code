import pandas as pd
import matplotlib.pyplot as plt
Production = [4,6,7,15,24,2,19,5,16,4,6,7,3,8,10,20,23]
plt.hist(Production,bins=5,color='pink')
plt.xlabel('class intervals')
plt.ylabel('frequency')
plt.title('Histogram showing production frequency.')
plt.show()
