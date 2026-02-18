import pandas as pd

# Reading the Excel file
df = pd.read_excel('C:/Users/deshin123/OneDrive/Documents/Data Projects/SA Population Growth/Bronze/World Population.xlsx')

# Defining the target country (South Africa)
target_country = 'South Africa'

# Checking if South Africa exists in the data
all_countries = df['Country Name'].unique()
south_africa_variants = ['South Africa', 'South Africa ', 'South africa', 'SOUTH AFRICA', 'RSA', 'ZAF']

found = False
actual_country_name = None

for variant in south_africa_variants:
    if variant in all_countries:
        actual_country_name = variant
        found = True
        break

if not found:
    #searching for partial matches
    for country in all_countries:
        if country and ('south' in str(country).lower() and 'africa' in str(country).lower()):
            actual_country_name = country
            found = True
            break

if not found:
    print(f"Country '{target_country}' not found in the dataset.")
    print("\nAvailable countries in the dataset:")
    for country in sorted(all_countries)[:50]:  # Showing first 50 countries
        print(f"  - {country}")
else:
    print(f"Found: {actual_country_name}")
    
    # Find the row for South Africa
    country_data = df[df['Country Name'] == actual_country_name]
    
    if not country_data.empty:
        # Extracting the population data (years 1960-2023)
        # Getting all year columns that exist
        year_columns = [str(year) for year in range(1960, 2024)]
        existing_columns = [col for col in year_columns if col in df.columns]
        
        # Reshaping the data from wide to long format
        melted_data = country_data.melt(
            id_vars=['Country Name', 'Country Code', 'Indicator Name', 'Indicator Code'],
            value_vars=existing_columns,
            var_name='Year',
            value_name='Population'
        )
        
        # Selecting the required columns
        result_df = melted_data[['Country Name', 'Country Code','Year', 'Population']].copy()
        
        # setting schema
        result_df['Country Name'] = result_df['Country Name'].astype(str)
        result_df['Country Code'] = result_df['Country Code'].astype(str)
        result_df['Year'] = result_df['Year'].astype(int)
        result_df['Population'] = result_df['Population'].astype(int)
        # Sorting by Year
        result_df = result_df.sort_values('Year').reset_index(drop=True)
        
        # Save to excel file
        output_path = 'C:/Users/deshin123/OneDrive/Documents/Data Projects/SA Population Growth/Silver/South Africa Population 1960-2023.xlsx'
        result_df.to_excel(output_path,index=False)
      
        
        print(f"\nSuccessfully extracted data for {actual_country_name}")
        print(f"Total years of data: {len(result_df)} (1960-2023)")
        print(result_df.head())