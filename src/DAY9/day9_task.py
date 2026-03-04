import pandas as pd
s1 = pd.Series([10,20,30,40])
s2 = pd.Series([10,20,30],index = ['a','b','c'])
print(s1)
print(s2)


print(s2['a'])
print(s2[['a','c']])

score = pd.Series([10,20,30,40])
print(score[score>20])

score1 =pd.Series([10,None,20,None])
print(score1.isnull())
print(score1.fillna(1))

names = pd.Series(['Alice','Bob','CHARLES'])
print(names.str.lower())
print(names.str.contains('a'))

