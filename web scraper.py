import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns

df=pd.read_csv('train.csv')
df['Survived']=df['Survived'].map({0:'Không sống sót',1:'Sống sót'})

sns.countplot(x='Survived', data=df)
plt.title('Số lượng người sống sót và không sống sót')
plt.show()
sns.kdeplot(x='Age',data=df)
plt.title('Binh cho')
plt.show()


