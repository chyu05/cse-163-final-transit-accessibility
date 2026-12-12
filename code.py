""""
Charlie Yu
CSE 163 AD
This program reads the transit datasets and computes the data
for the project.
"""

import pandas as pd
import geopandas as gpd

# read data
stops = pd.read_csv("data/raw_data/stops.txt")
trips = pd.read_csv("data/raw_data/trips.txt")
stop_times = pd.read_csv("data/raw_data/stop_times.txt")
neighborhoods = gpd.read_file(
    "data/raw_data/neighborhood_map_layers.geojson")
frequent = gpd.read_file(
    "data/raw_data/STPTE.geojson")

# filter out columns
stops = stops[["stop_id", "stop_name", "stop_lat", "stop_lon"]]
trips = trips["trip_id"]
stop_times = stop_times[["trip_id", "arrival_time", "stop_id"]]

# RQ1: merge data
stop_trips = pd.merge(
    stop_times, trips, on="trip_id", how="left"
)
stop_trips = stop_trips.merge(
    stops[["stop_id", "stop_name", "stop_lat", "stop_lon"]],
    on="stop_id", how="inner"
)
stop_frequency = (
    stop_trips.groupby(["stop_id", "stop_name", "stop_lat", "stop_lon"])
    .size().reset_index(name="total_arrivals")
)

# sort data and check for duplicate stop names
stop_frequency = stop_frequency.sort_values(by="total_arrivals",
                                            ascending=False)
dupe_checker = []
for i in stop_frequency["stop_name"]:
    if i not in dupe_checker:
        dupe_checker.append(i)
    else:
        dupe_checker.append(f"{i} (2)")
stop_frequency["stop_name2"] = dupe_checker
stop_frequency.to_csv("data/stop_frequency.csv", index=False)

# separating top 20 and bottom 20 to another .csv for easier viewing
stop_frequency_top = stop_frequency.head(20)
stop_frequency_bottom = stop_frequency.tail(20)
stop_frequency_combined = pd.concat(
    [stop_frequency_top, stop_frequency_bottom], ignore_index=True
)
stop_frequency_combined.to_csv("data/stop_frequency_combined.csv",
                               index=False)

# RQ2: match stop coords and crs
stop_locs = gpd.GeoDataFrame(stop_frequency,
                             geometry=gpd.points_from_xy(stop_frequency["stop_lon"],
                                                         stop_frequency["stop_lat"]),
                             crs="EPSG:4326")

# filter neighborhoods
neighborhoods = neighborhoods.rename(columns={"NEIGH_NAME": "Neighborhood"})
neighborhoods = neighborhoods[neighborhoods[
    "NEIGH_SUB_TYPE"] == "Coummunity Reporting Area"
]

# match stops to neighborhoods
neighborhood_stops = gpd.sjoin(
    stop_locs, neighborhoods[["Neighborhood", "geometry"]],
    how="inner", predicate="within"
)

# count and sort stops
neighborhood_counts = (
    neighborhood_stops.groupby("Neighborhood")["stop_id"].nunique()
    .reset_index(name="total_stops")
)
neighborhood_counts = neighborhood_counts.sort_values(
    by="total_stops", ascending=False)
neighborhood_counts.to_csv("data/neighborhood_stop_counts.csv",
                           index=False)

# RQ3:
# use neighborhood boundaries to filter stops first
neighborhood_stops = neighborhood_stops.drop(columns=["index_right"])
neighborhood_stops = neighborhood_stops.to_crs("EPSG:2926")
ftn_stops = gpd.sjoin_nearest(
    neighborhood_stops, frequent, how="left", distance_col="distance"
)

# check for stops that are not within a certain distance of an FTN
# ftn_stops = ftn_stops[ftn_stops["distance"] > 5280] (1 mile, no results)
# ftn_stops = ftn_stops[ftn_stops["distance"] > 2640] (1/2 mile, no results)
ftn_stops = ftn_stops[ftn_stops["distance"] > 1320]  # 60 results
ftn_stops.to_csv("data/ftn_stops.csv")
