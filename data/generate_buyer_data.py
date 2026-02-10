import pandas as pd
import random

# -------------------------
# LOAD TRADE DATA
# -------------------------
trade_df = pd.read_csv("data/trade_data.csv")

# -------------------------
# DERIVE YEARS ACTIVE
# -------------------------
years_active_df = (
    trade_df
    .groupby(["country", "hs_code"])["year"]
    .nunique()
    .reset_index()
    .rename(columns={"year": "years_active"})
)

# -------------------------
# SYNTHETIC BUYER NAME POOL
# -------------------------
buyer_name_pool = [
    "GlobalTrade Corp",
    "Prime Imports Ltd",
    "Universal Merchants",
    "Apex Trading Co",
    "BlueWave Commerce",
    "Summit Global Trading",
    "Vertex Importers",
    "Atlas Trade Group",
    "Horizon Merchants",
    "Pioneer Imports",
    "Sterling Trade Solutions",
    "CrossBorder Commerce",
    "Infinity Global Ltd",
    "EverRise Trading",
    "NorthStar Imports",
    "Unity Trade House",
    "Keystone Merchants",
    "Falcon Global Trade",
    "Metro Import Co",
    "Vanguard Traders",
    "WorldLink Commerce",
    "Bridgeway Imports",
    "Skyline Trading Group",
    "Continental Merchants",
    "Nova Trade Solutions",
    "GoldLeaf Imports",
    "SilverLine Trading",
    "Harbor Global Traders",
    "Axis Import Export",
    "CrestPoint Commerce",
    "Meridian Trade Corp",
    "BluePeak Imports",
    "Crown Global Trading",
    "TradeSphere Ltd",
    "SummitLine Merchants",
    "OceanGate Imports",
    "Frontier Trade Group",
    "Polaris Commerce",
    "Union Global Traders",
    "Zenith Imports",
    "AlphaBridge Trading",
    "EastWest Commerce",
    "TradeVista Solutions",
    "Legacy Import Co",
    "PrimeGate Traders",
    "HorizonLine Imports",
    "AtlasBridge Commerce",
    "Northway Global",
    "Beacon Trade Corp",
    "OmniTrade Solutions",
    "ClearPath Imports",
    "TerraNova Trading",
    "MetroLink Commerce",
    "CrestWave Imports",
    "GlobalReach Traders",
    "BlueAnchor Commerce",
    "TradeCraft Global",
    "IronGate Imports",
    "TrueNorth Trading",
    "PioneerGate Commerce",
    "SilkRoute Traders",
    "Gateway Global Imports",
    "Alliance Trade House",
    "MarketBridge Global",
    "WorldAxis Traders",
    "CargoPoint Imports",
    "TradeHub International",
    "SupplyLine Global",
    "OpenSea Commerce",
    "TransWorld Imports",
    "VentureTrade Corp",
    "BridgePoint Imports",
    "PrimeRoute Traders",
    "GlobalEdge Commerce",
    "Starline Imports",
    "UnityGate Trading",
    "TradeWorks Global",
    "HarborPoint Imports",
    "CrossWay Traders",
    "CoreLink Commerce",
    "TradeNova International",
    "GoldenBridge Imports",
    "GlobalSpan Traders",
    "TradeFront Solutions",
    "Coastline Commerce",
    "AtlasWay Imports",
    "GlobalMark Traders",
    "TrueWave Commerce",
    "TradeNest Global",
    "HorizonGate Imports",
    "WorldPrime Traders",
    "BridgeLine Commerce",
    "SummitBridge Imports",
    "TradeFlow International",
    "OpenGate Traders",
    "MarketLine Global",
    "TradeAxis Corp",
    "BlueRoute Imports",
    "GlobalTrack Traders",
    "PrimeWorld Commerce"
]


buyers = []
buyer_counter = 1

# -------------------------
# CREATE BUYERS
# -------------------------
for _, row in years_active_df.iterrows():
    country = row["country"]
    hs_code = row["hs_code"]
    years_active = int(row["years_active"])

    # 1–2 buyers per country-product pair
    num_buyers = random.randint(100, 200)

    for _ in range(num_buyers):
        buyer_id = f"B{buyer_counter:03d}"
        buyer_name = random.choice(buyer_name_pool)

        buyers.append({
            "buyer_id": buyer_id,
            "buyer_name": buyer_name,
            "country": country,
            "hs_code": int(hs_code),
            "years_active": years_active,
            "response_rate": round(random.uniform(0.65, 0.95), 2),
            "company_age": random.randint(3, 20)
        })

        buyer_counter += 1

# -------------------------
# CREATE DATAFRAME
# -------------------------
buyer_df = pd.DataFrame(buyers)

# -------------------------
# SAVE FILE
# -------------------------
buyer_df.to_csv("data/buyer_data.csv", index=False)

print("buyer_data.csv created successfully")
print(buyer_df.head())
print("\nTotal buyers:", len(buyer_df))
