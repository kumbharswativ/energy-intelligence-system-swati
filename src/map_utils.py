import pandas as pd

REGION_COORDS = {
    "TEXAS": [31.9686, -99.9018],
    "USA-NM": [34.5199, -105.8701],
    "USA-ND": [47.5515, -101.0020],
    "COLORADO": [39.5501, -105.7821],
    "USA-OK": [35.4676, -97.5164],
}

def add_coordinates(df):
    df = df.copy()
    df["lat"] = df["Region"].map(lambda x: REGION_COORDS.get(x, [None, None])[0])
    df["lon"] = df["Region"].map(lambda x: REGION_COORDS.get(x, [None, None])[1])
    return df.dropna(subset=["lat", "lon"])