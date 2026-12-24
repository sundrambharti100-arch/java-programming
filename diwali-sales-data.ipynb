import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns 
import warnings 
warnings.filterwarnings('ignore')
df = pd.read_csv(r"C:Diwali Sales Data.csv",encoding="ISO-8859-1")
df.head()
# Explore Data Analysis
df.head()
df.tail()
df.shape
df.info()
df.describe()
df.describe(include='object')
for col in df.describe(include='object').columns:
    print(col)
    print(df[col].unique())
    print("="*50)
df.info()
df.drop(['Status','unnamed1'],axis=1, errors='ignore', inplace=True)
df.info()
df.dropna(inplace=True)
df.info()
df.shape
df.isna().sum()
# change data type 
df.info()
df['Amount'] = df['Amount'].astype('int')
df.info()
df.head()
df[['Age','Orders','Amount']].describe()
df['Gender'].value_counts(normalize=True)

ax = sns.countplot(x=df['Gender'],data=df,palette=sns.color_palette("hls", 8))
plt.title('Comparison between the number of males and females.')
for bars in ax.containers: 
    ax.bar_label(bars)
data = df.groupby(['Gender'],as_index=False)['Amount'].sum()
data
# df.pivot_table(values='Amount',index='Gender',aggfunc='sum')
ax = sns.barplot(x='Gender',y='Amount',data=data,palette=sns.color_palette("hls", 8))

plt.show()
ax=  sns.countplot(data=df,x='Age Group',hue='Gender')

for bars in ax.containers: 
    ax.bar_label(bars)
Amont_Age = df.groupby('Age Group',as_index=False)['Amount'].sum().sort_values(by='Amount',ascending=False)
Amont_Age
sns.barplot(x='Age Group',y='Amount',data=Amont_Age,palette=sns.color_palette("Set2"))
total = sum(Amont_Age['Amount'])
for i , v in enumerate(Amont_Age['Amount']): 
    per = v / total * 100
    plt.text(i,v,f'{per:.1f}%',ha='center',va='bottom')
plt.show()
df
sales_state =df.groupby('State',as_index=False)['Orders'].sum().sort_values(by='Orders',ascending=False).head(10)
sales_state
plt.figure(figsize=(16,6))
sns.barplot(x='State',y='Orders',data=sales_state,palette=sns.color_palette("Set2"))
df
ax = sns.countplot(data=df , x='Marital_Status',palette=sns.color_palette("Set2"))
for bars in ax.containers: 
    ax.bar_label(bars)
df_marital = df['Marital_Status'].value_counts()
df_marital
plt.pie(x=df_marital,labels=['no marital','marital'],autopct='%1.1f%%')
plt.title('Marital Status Distribution')  
plt.show()
df.groupby(['Marital_Status','Gender'],as_index=False)['Amount'].sum()
sales_Marital_Status = df.groupby(['Marital_Status','Gender'],as_index=False)['Amount'].sum().sort_values(by='Amount',ascending=False)
sales_Marital_Status
plt.figure(figsize=(10,6))
sns.barplot(x='Marital_Status',y='Amount',hue='Gender',data=sales_Marital_Status)

plt.show()

df
plt.figure(figsize=(16,6))
ax = sns.countplot(data=df , x='Occupation',palette=sns.color_palette("Set2"))
for bars in ax.containers: 
    ax.bar_label(bars)
Product_Category_sales = df.groupby(['Product_Category'],as_index=False)['Amount'].sum().sort_values(by='Amount',ascending=False).head(10)
plt.figure(figsize=(20,6))
sns.barplot(data=Product_Category_sales , x='Product_Category',y='Amount',palette=sns.color_palette("Set2"))
plt.show()
# 1-from above grapha we can see that most the buyers are female
# 2- from above graph we can see that most of thr order total sales from Uttar pardesh ,, Maharashtra ,, Karnataka ,, Delhi
# 3- from above graph we can see that most of the buyer are not married woman and they have high purching power
# 4 - from above graph we can see that most of the buyers are working IT , Health care and aviatio 
# 5- from above graph we can see that most of the sold product are from food ,, clothing and electronic category
<h2 style="background: linear-gradient(135deg, #ff7e5f, #feb47b); color:white; padding:15px; text-align:center; border-radius:15px; box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.4);">
   Conlusion
</h2>
>
>

<h2 style="background:gold; color:black; padding:15px; text-align:center; border-radius:15px; box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.4);">
   Unmarried women age group btw 26-35 years from UP, Maharashtra, and Karnataka working in IT, Healthcare, and Aviation sector are more likely to buy products from Food, Clothing, and Electronics category.
</h2>
>
>
