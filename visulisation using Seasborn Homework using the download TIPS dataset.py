import pandas as p
import seaborn as s
import matplotlib.pyplot as plt
import numpy as n
d = p.read_csv("Tips Dataset.csv")
print(d.head())
print(d.info())
print(d.describe())
print(d.columns)
s.pairplot(d.select_dtypes(include=[n.number]))
plt.show()
s.heatmap(d.select_dtypes(include=[n.number]).corr(),annot= True)
plt.show()