import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import mplfinance as mpf
import charting

filepath= pd.read_csv(r"datasets\eurusd-m15-bid-2025-01-01-2026-12-01.csv")
file=filepath.sort_values(by='timestamp', ascending=False).reset_index(drop=True)

#swing highs

swing_highs_5=[]
#find highs in every 5 candlesticks
swing_highs_5_indexes=[]#their indexes
for i in range(0,len(file),2):
    candles=file['high'].iloc[i:i+2]

    highs=candles.max()
    indexes=candles.idxmax()

    swing_highs_5.append(float(highs))
    swing_highs_5_indexes.append(indexes)

swing_highs_main= []

#finding highs in the swing_5 by comparing them with their neighbors
for i in range(1, len(swing_highs_5)-1):# exclude 1st and last cz they don't have neighbours
    if swing_highs_5[i] >= swing_highs_5[i-1] and swing_highs_5[i] >= swing_highs_5[i+1]:# if swing is greater than neighbours

        price=float(swing_highs_5[i])
        index=swing_highs_5_indexes[i]
        timestamp_swing=float(file.loc[index,"timestamp"])

        swing_highs_main.append([index,price,timestamp_swing])

swing_highs_df=pd.DataFrame(swing_highs_main,columns=["index","price","timestamp"])

#resistance
recent_highs=swing_highs_df[swing_highs_df["index"] < 1000].copy()
recent_highs=recent_highs.sort_values(by="price",ascending=False)

tolerance=0.0005
price_zone_number=[]
zone=0
upper_boundary=None
for price in recent_highs["price"]:
    if upper_boundary is None or round(upper_boundary - price,5) > tolerance:
        zone+=1
        upper_boundary=price
    price_zone_number.append(zone)

recent_highs['zone']=price_zone_number



#swing lows

swing_lows_5=[]
swing_lows_5_indexes=[]
for i in range(0,len(file),2):
    candles=file["low"].iloc[i:i+2]
    swing_lows_5.append(candles.min())
    swing_lows_5_indexes.append(candles.idxmin())

swing_lows_main=[]
for i in range(1,len(swing_lows_5)-1):
    if swing_lows_5[i] <= swing_lows_5[i+1] and swing_lows_5[i] <= swing_lows_5[i-1]:
        price=float(swing_lows_5[i])
        index=swing_lows_5_indexes[i]
        timestamp=float(file.loc[index,"timestamp"])
        swing_lows_main.append([index,price,timestamp])

swing_lows_df=pd.DataFrame(swing_lows_main,columns=["index","price","timestamp"])
