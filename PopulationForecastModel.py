# -*- coding: utf-8 -*-
"""
Created on Sun Mar 16 12:39:53 2025

@author: Cebo
"""

import pandas as panda 
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score



file_path ="C:/Users/deshin123/OneDrive/Documents/Data Projects/SA Population Growth/Silver/South Africa Population 1960-2023.xlsx"

df = panda.read_excel(file_path)

#[row,column]
#[:,lastColumnIndex:TargetColumnIndex]
#selecting values of rows and columns to create a list for year and population
x = df.iloc[:,2:3].values.tolist()
y = df.iloc[:,3:4].values.tolist()



#Spliting data for training and testing
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=0)


# creating regression and Training of the model
model = LinearRegression()
model.fit(x_train, y_train)

# Forecasting on testing data
futureValue = np.array(x_test)
y_pred = model.predict(futureValue)

# Model Evaluation
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("RMSE:", rmse)
print("R2:", r2)


'''
Year = None

try:
    Year = int(input("Enter the year(2024-2100): "))
except Exception as e:
    print(f'Please Enter the correct year between 2023 and 2100 {e}')
    raise'''
