import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

filepath= pd.read_csv(r"datasets\eurusd-m15-bid-2025-01-01-2026-12-01.csv")
file=filepath.sort_values(by='timestamp', ascending=False).reset_index(drop=True)
swings_5=[]
#find highs in every 5 candlesticks
for i in range(0,len(file),5):
    candles=file['high'].iloc[i:i+5]

    highs=candles.max()
    swings_5.append(float(highs))

swing_highs = []

#finding highs in them
for i in range(1, len(swings_5)-1):#exclude 1st and last cz they don't have neighbours
    if swings_5[i] > swings_5[i-1] and swings_5[i] > swings_5[i+1]:#if swing is greater than its neighbours
        swing_highs.append(float(swings_5[i]))
print(swings_5[0:50])
print(swing_highs)
