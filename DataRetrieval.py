import pandas as panda 
#downloaded data from world bank and stored in the following path
file_path ="C:/Users/deshin123/OneDrive/Documents/Data Analysis/Data/World Population.xlsx"

df = panda.read_excel(file_path)
print(df.head())

df.to_excel('C:/Users/deshin123/OneDrive/Documents/Data Projects/SA Population Growth/Bronze/World Population.xlsx', index=False)
print("Data saved to Bronze folder successfully.")