import pandas as pd
import requests
import os


API_KEY = os.getenv("EIA_API_KEY")


def load_data():
    url = (
        "https://api.eia.gov/v2/petroleum/crd/crpdn/data/"
        f"?api_key={API_KEY}"
        "&frequency=annual"
        "&data[0]=value"
        "&facets[duoarea][]=SCO"
        "&facets[duoarea][]=SND"
        "&facets[duoarea][]=SNM"
        "&facets[duoarea][]=SOK"
        "&facets[duoarea][]=STX"
        "&start=2015"
        "&end=2023"
        "&offset=0"
        "&length=5000"
    )

    response = requests.get(url)
    response.raise_for_status()

    json_data = response.json()
    records = json_data["response"]["data"]

    df = pd.DataFrame(records)

    # Keep only useful columns
    df = df[["period", "area-name", "value", "units"]].copy()

    # Keep only annual production (MBBL)
    df = df[df["units"] == "MBBL"]

    # Rename columns
    df.rename(columns={
        "period": "Year",
        "area-name": "Region",
        "value": "Production"
    }, inplace=True)

    # Convert types
    df["Year"] = pd.to_numeric(df["Year"])
    df["Production"] = pd.to_numeric(df["Production"])

    # Sort nicely
    df = df.sort_values(["Region", "Year"]).reset_index(drop=True)

    return df