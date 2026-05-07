import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_excel('C:/Users/mysel/Downloads/California.xlsx')
#Display the first few rows of the dataset
print("First few rows of the dataset :")
print(df.head())
#print(df.nunique())
#print(df.describe().T)
print(df.shape)
def plot_histograms(dataframe):
    dataframe.hist(bins=20,figsize=(15,10),color='skyblue',edgecolor='black')
    plt.suptitle("Histograms for numerical features",fontsize=16)
    plt.show()
def plot_boxplots(dataframe):
    num_columns=dataframe.select_dtypes(include=[np.number]).columns
    for column in num_columns:
        plt.figure(figsize=(10,5))
        sns.boxplot(data=dataframe,x=column,color='lightgreen')
        plt.title(f'box plot of {column}',fontsize=14)
        plt.show()
def analyze_outliers(dataframe):
    num_columns=dataframe.select_dtypes(include=[np.number]).columns
    for column in num_columns:
        Q1=dataframe[column].quantile(0.25)
        Q3=dataframe[column].quantile(0.75)
        IQR=Q3-Q1
        lower_bound=Q1-1.5*IQR
        upper_bound=Q3+1.5*IQR
        outliers=dataframe[(dataframe[column]<lower_bound)|(dataframe[column]>upper_bound)]
        print(f'Feature:{column}')
        print(f'number of outliers : {len(outliers)}')
        print(f'outliers values :\n{ outliers[column].values}\n')

print("\n---plotting histograms--\n")
plot_histograms(df)
print("\n---plotting boxplots--\n")
plot_boxplots(df)
print("\n---analyze_outliers--\n")
analyze_outliers(df)
