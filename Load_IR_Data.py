# Data Loading Functions
# Marcos Costa Santos Carreira
# 2024


# Imports

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Plot Historical Overnight Rates


def plot_hist(data, field, title):
    data[field].plot(figsize=(9, 6))
    plt.title(title)


# Import SETA

def import_seta():
    return pd.read_csv('data/SETA.csv', index_col=0)


# Import DI


def import_di1():
    return pd.read_csv('data/df_all_DI1.csv', index_col=0).dropna(subset=['PX_SETTLE', 'MATURITY'])


# Import SOFR


SOFR_mats_10 = ['A', 'B', 'C',
                'F', 'I', '1',
                '1F',
                '2', '3', '4', '5',
                '6', '7', '8', '9', '10']

sofr_yrs_10 = [1/12, 2/12, 3/12,
               6/12, 9/12, 1,
               3/2,
               2, 3, 4, 5,
               6, 7, 8, 9, 10]

sofr_sqrt_yrs_10 = np.sqrt(sofr_yrs_10)
sofr_dict_sqrt_mats_10 = dict(zip(SOFR_mats_10, sofr_sqrt_yrs_10))


def import_sofr():
    return pd.read_csv('data/df_all_SOFR_10.csv', index_col=0)


# Import Swaptions

def import_swpt():
    return pd.read_csv('data/df_all_Swpt_10.csv', index_col=0)


# DI1 sqrt of dates

def sqrtt_di1(df, date):
    mats = np.sqrt(df.loc[date]['MATURITY'].values)
    rates = df.loc[date]['PX_SETTLE'].values
    return pd.Series(rates, index=mats)


# SOFR maturities

def get_sofr_str_mats(dict_mats, codes):
    return [dict_mats[str(m)] for m in list(codes)]


def sqrtt_sofr(df, date):
    mats = get_sofr_str_mats(sofr_dict_sqrt_mats_10, (df.loc[date])['MATURITY'].values)
    rates = (df.loc[date])['PX_LAST'].values
    return pd.Series(rates, index=mats)


def plot_sofr_10(df, dict_mats, date, xlabel, ylabel):
    plt.rcParams['figure.figsize'] = [8, 5]
    plt.plot(get_sofr_str_mats(dict_mats, (df.loc[date])['MATURITY'].values),
             (df.loc[date])['PX_LAST'].values, marker='x')
    plt.title(date)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
