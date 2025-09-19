import pandas as pd
print(pd.__version__)
# create a DataFrame
mydataset={
    'prolong':["python","java","c++","SQL"],
    'Rating':[4,5,3.5,4]
}
myvar=pd.DataFrame(mydataset)
print(myvar)

# create series
a=[10,20,30,40,50,60,70]
b=pd.Series(a)
print(b)
b=pd.Series(a,index=["a","b","c","d","e","f","g"])
print(b)