# Brazil Calendar Functions
# Marcos Costa Santos Carreira
# Jul-2024

# Imports

import numpy as np
import pandas as pd

import datetime as dtt

from pandas.tseries.offsets import *

# Auxiliar datetime function

def pdt(year, month, day):
    return pd.to_datetime(dtt.datetime(year, month, day))

# Computus ( http://en.wikipedia.org/wiki/Computus ) functions

def IanTaylorEasterJscr(year):
    a = year % 19
    b = year >> 2
    c = b // 25 + 1
    d = (c * 3) >> 2
    e = ((a * 19) - ((c * 8 + 5) // 25) + d + 15) % 30
    e += (29578 - a - e * 32) >> 10
    e -= ((year % 7) + b - d + e + 2) % 7
    d = e >> 5
    day = e - d * 31
    month = d + 3
    return year, month, day


def ITEJ(year):
    a = year % 19
    b = year >> 2
    c = b // 25 + 1
    d = (c * 3) >> 2
    e = ((a * 19) - ((c * 8 + 5) // 25) + d + 15) % 30
    e += (29578 - a - e * 32) >> 10
    e -= ((year % 7) + b - d + e + 2) % 7
    d = e >> 5
    day = e - d * 31
    month = d + 3
    return pdt(year, month, day)


def ReligiousHolidays(year):
    easter = ITEJ(year)
    shrvmon = easter - 48*pd.tseries.offsets.DateOffset()
    shrvtue = easter - 47*pd.tseries.offsets.DateOffset()
    goodfri = easter - 2*pd.tseries.offsets.DateOffset()
    corpchr = easter + 60*pd.tseries.offsets.DateOffset()
    return [shrvmon, shrvtue, goodfri, corpchr]


# Other holidays


def lastbdy(year):
    offset = pd.tseries.offsets.BYearEnd()
    return offset.rollforward(pdt(year, 1, 1))


# Fixed and Floating Holidays


def getFixedHolidaysBR(startyear, endyear, val_date):
    listmd_to2023 = [[1, 1], [4, 21], [5, 1], [9, 7], [10, 12], [11, 2], [11, 15], [12, 25]]
    listmd_from2024 = [[1, 1], [4, 21], [5, 1], [9, 7], [10, 12], [11, 2], [11, 15], [11, 20], [12, 25]]
    ans = []
    for y in range(startyear, endyear+1):
        if y <= 2023:
            for d in listmd_to2023:
                ans = ans + [pdt(y, d[0], d[1])]
        else:
            if val_date > pdt(2023, 12, 21):
                for d in listmd_from2024:
                    ans = ans + [pdt(y, d[0], d[1])]
            else:
                for d in listmd_to2023:
                    ans = ans + [pdt(y, d[0], d[1])]
    return ans


def getFixedHolidaysBVMF(startyear, endyear, val_date):
    listmd_to2021 = [[1, 25], [7, 9], [11, 20], [12, 24]]
    listmd_from2022 = [[11, 20], [12, 24]]
    ans = []
    for y in range(startyear, endyear+1):
        if val_date <= pdt(2021, 12, 31):
            for d in listmd_to2021:
                if not( d == [11, 20] and y < 2004 ):
                    ans = ans + [pdt(y, d[0], d[1])]
        else:
            for d in listmd_from2022:
                if not( d == [11, 20] and y < 2004 ):
                    ans = ans + [pdt(y, d[0], d[1])]
    return ans


def FloHolBRd(startingyear, endyear):
    ans = []
    for y in range(startingyear, endyear+1):
        ans = ans + ReligiousHolidays(y)
    return ans


def FloHolBVMFd(startingyear, endyear):
    ans = []
    for y in range(startingyear, endyear+1):
        ans = ans + [lastbdy(y)]
    return ans


# Business Days Functions


def bdbt(date1, date2, cal):
    return cal[date2] - cal[date1]
