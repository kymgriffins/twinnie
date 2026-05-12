#investigating elements within each feature
from data_loader import load_data

raw_raw = load_data()
import pandas as pd
import numpy as np
import seaborn as sns
from matplotlib import pyplot as plt
for column in raw_raw:
    unique_vals = np.unique(raw_raw[column].fillna('0'))
    nr_values = len(unique_vals)
    if nr_values <= 12:
        print('The number of values for feature {} :{} -- {}'.format(column, nr_values,unique_vals))
    else:
        print('The number of values for feature {} :{}'.format(column, nr_values))
# Checking for null values
raw_raw.isnull().sum()

#VISUALIZING THE DATA
#USING COUNTPLOT TO CHECK IF THE DATA IS BALANCED
plt.figure(figsize=(8, 6))
sns.countplot(data=raw_raw, x="Exited")
plt.title("Count Plot of Exited", fontsize=16)
plt.xlabel("Exited", fontsize=14)
plt.ylabel("Count", fontsize=14)
plt.xticks([0, 1], labels=["Not Exited", "Exited"])
plt.show()

#CLEANING THE DATA
# limiting the data
raw_raw_v = raw_raw[['CreditScore', 'City',
       'Gender', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 'HasCrCard',
       'IsActiveMember', 'EstimatedSalary', 'Exited']]
# Visualizing
plot = sns.pairplot(raw_raw_v, hue='Exited', palette={0: 'blue', 1: 'red'})
plt.show()

#investigate all of our y features
#predictable features
features = ['City' , 'Age' , 'Gender' ,'Tenure' , 'NumOfProducts', 'HasCrCard', 'IsActiveMember']
for f in features:
    plt.figure(figsize=(12, 6))
    
    if f == 'City':
        sns.countplot(y=f, data=raw_raw_v, hue='Exited', palette="Set1")
    else:
        sns.countplot(x=f, data=raw_raw_v, hue='Exited', palette="Set1")
    
    plt.title(f"{f} vs Exited")
    plt.xticks(rotation=45)
    plt.show()
    # Investigating the distribution of all Numerical values

# identifying all numeric columns
numerics = ['int16', 'int32', 'int64', 'float16', 'float32', 'float64']
n_variables = raw_raw_v.select_dtypes(include=numerics).columns

# Increases the size of sns plots
sns.set (rc={'figure.figsize':(8,5)})

for c in n_variables:    
    x = raw_raw_v[c].values
    ax = sns.boxplot(x, color = '#D1EC46')
    print('The meadian is: ', raw_raw_v[c].median())
    plt.title(c)
    plt.show()

    #PREPARING THE FINAL DATA FRAME
    # Making categorical variables into numeric representation
new_raw_data = pd.get_dummies(raw_raw_v, columns = ['City', 'Gender', 'HasCrCard', 'IsActiveMember'])

# Scaling our columns
from sklearn.preprocessing import MinMaxScaler
# Making categorical variables into numeric representation
def preprocess_data():

    # (Make sure raw_raw_v is defined above this or loaded inside)
    
    new_raw_data = pd.get_dummies(
        raw_raw_v,
        columns=['City', 'Gender', 'HasCrCard', 'IsActiveMember']
    )

    scale_vars = ['CreditScore','EstimatedSalary','Tenure',
                  'Balance','Age','NumOfProducts']

    scaler = MinMaxScaler()
    new_raw_data[scale_vars] = scaler.fit_transform(new_raw_data[scale_vars])

    return new_raw_data

