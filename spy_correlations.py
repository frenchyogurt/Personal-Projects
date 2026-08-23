import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# all data sourced from marketwatch as of 8/22/2026

# Gold Index:
# initial data cleaning + visualization
spy=pd.read_csv('spy_data.csv')
gold=pd.read_csv('gold_data.csv')
spy['Date'] = pd.to_datetime(spy['Date'])
gold['Date'] = pd.to_datetime(gold['Date'])
for col in ['Open', 'High', 'Low', 'Close']:
    gold[col] = gold[col].str.replace(',', '').astype(float)
fig, axes=plt.subplots(2,1)
axes[0].plot(gold['Date'],gold['Close'])
axes[1].plot(spy['Date'],spy['Close'])
plt.show()
# convert to log returns
spy['Log_Returns'] = np.log(spy['Close'] / spy['Close'].shift(1))
gold['Log_Returns'] = np.log(gold['Close'] / gold['Close'].shift(1))
# join the dataframes
df = pd.merge(spy[['Date', 'Log_Returns']], gold[['Date', 'Log_Returns']], on='Date', suffixes=('_spy', '_gold'))
# drop null values
df = df.dropna()
# find correlation (0.26)
corr = df['Log_Returns_spy'].corr(df['Log_Returns_gold'])
print('Correlation: ',corr)
# scatterplots
plt.scatter(df['Log_Returns_spy'], df['Log_Returns_gold'])
plt.xlabel('Log Returns SPY')
plt.ylabel('Log Returns Gold')
plt.title('Log Returns of SPY vs Gold')
plt.show()

# STOXX 600 (Europe)
# initial data cleaning + visualization
stoxx=pd.read_csv('stoxx_data.csv')
stoxx['Date'] = pd.to_datetime(stoxx['Date'])
plt.plot(stoxx['Date'],stoxx['Close'])
plt.show()
# convert to log returns
stoxx['Log_Returns'] = np.log(stoxx['Close'] / stoxx['Close'].shift(1))
# join the dataframes
df = pd.merge(spy[['Date', 'Log_Returns']], stoxx[['Date', 'Log_Returns']], on='Date', suffixes=('_spy', '_stoxx'))
# drop null values
df = df.dropna()
# find correlation (0.55)
corr = df['Log_Returns_spy'].corr(df['Log_Returns_stoxx'])
print('Correlation: ',corr)
# scatterplots
plt.scatter(df['Log_Returns_spy'], df['Log_Returns_stoxx'])
plt.xlabel('Log Returns SPY')
plt.ylabel('Log Returns STOXX')
plt.title('Log Returns of SPY vs STOXX')
plt.show()
