
import re

import pandas as pd
import numpy as np
from clean import clean_gas_prices, clean_kwh_prices, clean_cars

gas = clean_gas_prices()
cars = clean_cars()

car_pricing = cars.copy()

car_pricing["type"] = np.select(
    [
        car_pricing["Trim Description"].fillna("").str.contains(r"diesel|tdi|dsl", case=False, na=False) |
        car_pricing["Trim Name"].fillna("").str.contains(r"diesel|tdi|dsl", case=False, na=False) |
        car_pricing["Model Name"].fillna("").str.contains(r"diesel|tdi|dsl", case=False, na=False),
        car_pricing["Trim Description"].fillna("").str.contains(r"hybrid", case=False, na=False) |
        car_pricing["Trim Name"].fillna("").str.contains(r"hybrid", case=False, na=False) |
        car_pricing["Model Name"].fillna("").str.contains(r"hybrid", case=False, na=False)|
        car_pricing["Submodel Name"].fillna("").str.contains(r"hybrid", case=False, na=False)|
        car_pricing["Mileage Epa Combined Mpg Electric"].notna() &
        car_pricing["Mileage Epa Kwh 100 Mi Electric"].notna(),
        car_pricing["Mileage Epa Combined Mpg Electric"].notna() |
        car_pricing["Mileage Epa Kwh 100 Mi Electric"].notna(),
    ],
    [ "diesel", "hybrid","electric"],
    default="gas"
)

car_pricing = car_pricing[
    car_pricing["type"] != "diesel"
]
car_pricing = car_pricing[
    car_pricing["type"] != "electric"
]

car_pricing["mileage"] = car_pricing["Mileage Combined Mpg"]

trim = car_pricing["Trim Description"].fillna("")
car_pricing["doors"] = trim.str.extract(r"(\d+)\s*dr", expand=False)
car_pricing["body type"] = trim.str.extract(r"\d+\s*dr\s+(.+?)\s*\(", expand=False)
car_pricing["drive type"] = trim.str.extract(
    r"(?i)\b(DRW|SRW|AWD|4WD|4X4|4X2|2WD|FWD|RWD)\b",
    expand=False,
).str.upper()
car_pricing["body type"] = (
    car_pricing["body type"]
    .str.replace(r"\s+(?:\d+(?:\.\d+)?\s*ft\.?\s*)?(?:SB|LB|EB|CB)\b", "", regex=True, case=False)
    .str.replace(r"\b(?:DRW|SRW|AWD|4WD|4X4|4X2|2WD|FWD|RWD)\b", "", regex=True, case=False)
    .str.split("w/").str[0]
    .str.strip()
)
car_pricing["engine liters"] = trim.str.extract(r"(\d+?\.\d*)L", expand=False)
car_pricing["cylinders"] = (trim.str.extract(r"(\d+)cyl", expand=False))
car_pricing["turbo"] = (trim.str.contains(r"turbo", case=False, na=False))
car_pricing["transmission"] = trim.str.extract(r"\b(\d{1,2}\s*(?:AM|A|M)|CVT|EVT|1?DD)\s*\)$",flags=re.IGNORECASE,expand=False).str.upper()

car_pricing.drop(columns=["Trim Description", "Trim MSRP", "Trim Id","Trim Name", 
                          "Mileage Epa Combined Mpg Electric", "Mileage Epa Kwh 100 Mi Electric", 
                          "Mileage Fuel Tank Capacity", "Mileage Combined Mpg", 
                          "Mileage Battery Capacity Electric"], inplace=True)

car_pricing.drop_duplicates(inplace=True)

car_pricing = car_pricing.dropna()


numeric_features = [
    "doors",
    "engine liters",
    "cylinders"
]
for col in numeric_features:
    car_pricing[col] = pd.to_numeric(
        car_pricing[col],
        errors="coerce"
    )

car_pricing.to_csv(
    "data/car_pricing_final.csv",
    index=False
)
