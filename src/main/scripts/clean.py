import pandas as pd

# Update the file path according to the file name
file_path = 'data/AIS_2020_01_03.csv'
output_path = 'data/cleaned/AIS_2020_01_03_clean.csv'

# Initialize an empty list to store the 'gold' data
cargo_only = []

# Process in 'chunks' of ~ rows to save memory
for chunk in pd.read_csv(file_path, chunksize=100000):
    # 1. Keep only Cargo (70-79) and Tankers (80-89)
    filtered = chunk[chunk['VesselType'].between(70, 89)].copy()
    
    # 2. Convert time to actual Python datetime objects
    filtered['BaseDateTime'] = pd.to_datetime(filtered['BaseDateTime'])
    
    cargo_only.append(filtered)

# Combine the filtered chunks
df = pd.concat(cargo_only)

# 3. Downsample: Keep only one ping per ship, per hour
df_hourly = df.sort_values('BaseDateTime').groupby(['MMSI', df['BaseDateTime'].dt.hour]).first()

# Save your new, lean dataset
df_hourly.to_csv(output_path)
print(f"Success! Reduced ~ million rows to {len(df_hourly)} rows.")