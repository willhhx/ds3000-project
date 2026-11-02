import requests
import pandas as pd

BASE = "https://api.worldbank.org/v2"

INDICATORS = {
    "gdp_per_capita": "NY.GDP.PCAP.CD",
    "life_expectancy": "SP.DYN.LE00.IN",
    "population": "SP.POP.TOTL",
    "school_enrollment": "SE.SEC.ENRR",
}

# The date range for the data we want to download from the World Bank API
DATE_RANGE = "2018:2023"


def get_indicator(code, name):
    url = f"{BASE}/country/all/indicator/{code}"
    params = {"date": DATE_RANGE, "mrnev": 1, "format": "json", "per_page": 1000}
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    rows = response.json()[1]
    df = pd.DataFrame(
        {
            "iso3": [r["countryiso3code"] for r in rows],
            "country": [r["country"]["value"] for r in rows],
            name: [r["value"] for r in rows],
        }
    )
    return df


def get_real_countries():
    url = f"{BASE}/country"
    response = requests.get(url, params={"format": "json", "per_page": 400}, timeout=30)
    response.raise_for_status()
    rows = response.json()[1]
    return {r["id"] for r in rows if r["region"]["value"] != "Aggregates"}


def build_dataset():
    tables = [get_indicator(code, name) for name, code in INDICATORS.items()]

    # merge all indicators on the country code
    merged = tables[0]
    for table in tables[1:]:
        merged = merged.merge(table.drop(columns="country"), on="iso3", how="inner")

    # keep only real countries
    merged = merged[merged["iso3"].isin(get_real_countries())]

    # drop rows with any missing values and any duplicates
    merged = merged.dropna().drop_duplicates(subset="iso3").reset_index(drop=True)
    return merged


if __name__ == "__main__":
    df = build_dataset()
    df.to_csv("world_bank_clean.csv", index=False)
    print(df.shape)
    print(df.head())
    print(df.describe())
