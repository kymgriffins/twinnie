import pandas as pd
import numpy as np
import seaborn as sns
from matplotlib import pyplot as plt
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import pickle
import plotly.express as px
import streamlit as st
from sklearn.preprocessing import MinMaxScaler
# pip install xgboost
# pip install graphviz

# loading excel
raw_raw = pd.read_excel(r"C:\Users\USER PC\OneDrive\Desktop\churn\kenyan_bank_data.xlsx")
# Source: AI FORMULATED FROM  https://www.kaggle.com/datasets/saurabhbadole/bank-customer-churn-prediction-dataset

# to see your directory: os.getcwd()
# pd.set_option('display.max_rows', None) # display all rows
# pd.set_option('display.max_columns', None) # display all columns

print(raw_raw.head())

