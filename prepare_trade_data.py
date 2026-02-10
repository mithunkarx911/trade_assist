import pandas as pd

# 1. Load data with proper encoding and prevent column shifting
try:
    # index_col=False is crucial here to prevent the 'AttributeError'
    df = pd.read_csv('raw_comtrade.csv', 
                     encoding='ISO-8859-1', 
                     index_col=False, 
                     low_memory=False)
except UnicodeDecodeError:
    df = pd.read_csv('raw_comtrade.csv', 
                     encoding='cp1252', 
                     index_col=False, 
                     low_memory=False)

# 2. Filter for Import records (Case-insensitive)
# We convert to string first to be safe
df_imports = df[df['flowDesc'].astype(str).str.contains('Import', case=False, na=False)].copy()

# 3. Check if we found data
if df_imports.empty:
    print("No 'Import' data found. Please check column 'flowDesc' unique values:")
    print(df['flowDesc'].unique())
else:
    # 4. Rename and Select Columns
    column_mapping = {
        'refYear': 'year',
        'reporterDesc': 'country',
        'cmdCode': 'hs_code',
        'primaryValue': 'import_value',
        'qty': 'import_quantity'
    }

    trade_data = df_imports[list(column_mapping.keys())].rename(columns=column_mapping)

    # 5. Data Cleaning
    # Convert values to numeric, turning errors (like empty strings) into 0
    trade_data['import_value'] = pd.to_numeric(trade_data['import_value'], errors='coerce').fillna(0)
    trade_data['import_quantity'] = pd.to_numeric(trade_data['import_quantity'], errors='coerce').fillna(0)
    trade_data['year'] = trade_data['year'].astype(int)

    # 6. Save to new CSV
    trade_data.to_csv('trade_data.csv', index=False)
    print(f"Success! Created 'trade_data.csv' with {len(trade_data)} rows.")