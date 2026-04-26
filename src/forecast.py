import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

def forecast_production(df, forecast_end_year=2030):
    df = df.sort_values("Year").copy()

    # Train linear regression on historical data
    X = df[["Year"]]
    y = df["Production"]

    model = LinearRegression()
    model.fit(X, y)

    # Historical years
    historical_df = df.copy()
    historical_df["Type"] = "Actual"

    # Future years
    last_actual_year = df["Year"].max()
    future_years = np.arange(last_actual_year + 1, forecast_end_year + 1)

    if len(future_years) > 0:
       region_name = df["Region"].iloc[0]
       unit = df["units"].iloc[0] if "units" in df.columns else "MBBL"
       future_df = pd.DataFrame({"Year": future_years})
       future_df["Production"] = model.predict(future_df[["Year"]]).round(0)
       future_df["Region"] = region_name
       future_df["units"] = unit
       future_df["Type"] = "Forecast"
       combined_df = pd.concat([historical_df, future_df], ignore_index=True)
    else:
        combined_df = historical_df

    return combined_df

