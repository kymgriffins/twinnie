import pandas as pd
import numpy as np
import seaborn as sns
from matplotlib import pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from data_loader import load_data

def preprocess_data():
    """
    Load raw Kenyan bank data, perform one-hot encoding on categorical attributes,
    and fit/scale numeric attributes using MinMaxScaler.
    
    Returns:
        new_raw_data (pd.DataFrame): The preprocessed and scaled DataFrame.
        scaler (MinMaxScaler): The fitted scaler instance used for scaling numeric features.
    """
    raw_raw = load_data()
    raw_raw_v = raw_raw[[
        'CreditScore', 'City', 'Gender', 'Age', 'Tenure', 'Balance', 
        'NumOfProducts', 'HasCrCard', 'IsActiveMember', 'EstimatedSalary', 'Exited'
    ]]
    
    # Making categorical variables into numeric representation
    new_raw_data = pd.get_dummies(
        raw_raw_v,
        columns=['City', 'Gender', 'HasCrCard', 'IsActiveMember']
    )

    scale_vars = [
        'CreditScore', 'EstimatedSalary', 'Tenure',
        'Balance', 'Age', 'NumOfProducts'
    ]

    scaler = MinMaxScaler()
    new_raw_data[scale_vars] = scaler.fit_transform(new_raw_data[scale_vars].astype(float))

    return new_raw_data, scaler


if __name__ == "__main__":
    # This block executes only when running data_preprocessing.py directly.
    # It contains all exploratory data analysis (EDA) and visualizations.
    print("Running exploratory data analysis...")
    raw_raw = load_data()
    
    # Investigating elements within each feature
    for column in raw_raw:
        unique_vals = np.unique(raw_raw[column].fillna('0'))
        nr_values = len(unique_vals)
        if nr_values <= 12:
            print('The number of values for feature {} :{} -- {}'.format(column, nr_values, unique_vals))
        else:
            print('The number of values for feature {} :{}'.format(column, nr_values))
            
    # Checking for null values
    print("\nNull values check:")
    print(raw_raw.isnull().sum())

    # Count plot to check if the data is balanced
    plt.figure(figsize=(8, 6))
    sns.countplot(data=raw_raw, x="Exited")
    plt.title("Count Plot of Exited", fontsize=16)
    plt.xlabel("Exited", fontsize=14)
    plt.ylabel("Count", fontsize=14)
    plt.xticks([0, 1], labels=["Not Exited", "Exited"])
    plt.show()

    # Clean / limit raw features for visualizations
    raw_raw_v = raw_raw[[
        'CreditScore', 'City', 'Gender', 'Age', 'Tenure', 'Balance', 
        'NumOfProducts', 'HasCrCard', 'IsActiveMember', 'EstimatedSalary', 'Exited'
    ]]
    
    # Pairplot
    plot = sns.pairplot(raw_raw_v, hue='Exited', palette={0: 'blue', 1: 'red'})
    plt.show()

    # Visualizing individual features vs target variable
    features = ['City', 'Age', 'Gender', 'Tenure', 'NumOfProducts', 'HasCrCard', 'IsActiveMember']
    for f in features:
        plt.figure(figsize=(12, 6))
        if f == 'City':
            sns.countplot(y=f, data=raw_raw_v, hue='Exited', palette="Set1")
        else:
            sns.countplot(x=f, data=raw_raw_v, hue='Exited', palette="Set1")
        plt.title(f"{f} vs Exited")
        plt.xticks(rotation=45)
        plt.show()

    # Identifying and plotting numeric boxplots
    numerics = ['int16', 'int32', 'int64', 'float16', 'float32', 'float64']
    n_variables = raw_raw_v.select_dtypes(include=numerics).columns
    sns.set(rc={'figure.figsize': (8, 5)})

    for c in n_variables:    
        x = raw_raw_v[c].values
        ax = sns.boxplot(x=x, color='#D1EC46')
        print('The median of {} is: '.format(c), raw_raw_v[c].median())
        plt.title(c)
        plt.show()
