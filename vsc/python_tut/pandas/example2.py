import pandas as pd
# create series using dictionary
week={1:"sunday",2:"monday",3:"Tuesday",4:"Wednesday",5:"Thrusday",6:"Friday",7:"Saturday"}
a=pd.Series(week)
print(a)
dataset={
    "calories":[240,348,200,250],
    "Days":[30,40,2,34]
}
# loading the data into datafame
dataframe=pd.DataFrame(dataset)
print(dataframe)
# locating the data into dataframe
print(dataframe.loc[1])
print(dataframe.loc[2])
print(dataframe.loc[3])

