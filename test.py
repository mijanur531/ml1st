import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
df = pd.read_csv("/workspaces/ml1st/AI_Job_Market_Trends_2026.csv")
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
