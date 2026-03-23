import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris 
iris = load_iris()
df = pd.DataFrame(data=iris.data,columns =iris.feature_names)
df['species']=iris.target
df['species']=df['species'].map({i:species for i,species in enumerate(iris.target_names)})
print("frist 5 rows of dataset:")
print (df.head())
print("\n dataset info:")
df.info()
print("\n summary statistics:")
print(df.describe())
sns.pairplot(df,hue="species")
plt.spbtitle("pairplot od iris features by species",y=1.02)
plt.show()
plt.figure(figurefigsize=(8,6))
sns.heatmap(df.iloc[:, :-1].corr(), annot=True,cmap='coolwarm')
plt.title("correlation matrics")
plt.show()
for feature in iris.feature_name:
    plt.figure(figsize=(6,4))
    sns.boxplot(x='specis',y=feature,dat=df)
    plt.title(f"{feature.capitalsize}by species")
    plt.show()
