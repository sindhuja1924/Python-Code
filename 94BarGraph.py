import matplotlib.pyplot as dt
a = ['I.P','Eng','Sci','Eco','Acc']
b = [99,95,90,93,91]
dt.bar(a,b,color=('blue','orange','green','red','yellow'))
dt.title("Student Report")
dt.xlabel("Subject")
dt.ylabel("Marks")
dt.show()
