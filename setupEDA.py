import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('high_diamond_ranked_10min.csv')

print(df.shape)

print(df.isnull().sum())

print(df['blueWins'].value_counts(normalize=True))

print(df.describe())
