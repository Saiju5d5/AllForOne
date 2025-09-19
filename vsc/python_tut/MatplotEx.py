import matplotlib.pyplot as plt
data=[1,2,3,4,2,3,4,5,2,4,5,6]
plt.hist(data,bins=6,color='green')
plt.title("Histogram")
plt.xlabel("value")
plt.ylabel("Frequency")
plt.show()