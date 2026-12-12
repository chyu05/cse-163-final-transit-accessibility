""""
Charlie Yu
CSE 163 AD
This program tests various dataset statistics for the project report.
"""

import pandas as pd
import geopandas as gpd

stops = pd.read_csv("data/raw_data/stops.txt")
trips = pd.read_csv("data/raw_data/trips.txt")
stop_times = pd.read_csv("data/raw_data/stop_times.txt")
neighborhoods = gpd.read_file(
    "data/raw_data/neighborhood_map_layers.geojson")
frequent = gpd.read_file(
    "data/raw_data/STPTE.geojson")
stop_frequency = pd.read_csv("data/stop_frequency_combined.csv")
neighborhood_counts = pd.read_csv("data/neighborhood_stop_counts.csv")
ftn_stops = pd.read_csv("data/ftn_stops.csv")
DCC = "Downtown Commercial Core"


def test_rq1():
    assert stop_frequency.shape[0] == 40 and stop_frequency.shape[1] == 5
    assert stop_frequency["stop_name"][0] == "3rd Ave & Virginia St"
    assert stop_frequency["total_arrivals"].max() == 2791
    assert stop_frequency["total_arrivals"].min() == 1


def test_rq2():
    assert neighborhood_counts.shape[0] == 53
    assert neighborhood_counts.shape[1] == 2
    assert neighborhood_counts["Neighborhood"][0] == "Queen Anne"
    assert neighborhood_counts["Neighborhood"].iloc[-1] == "Belltown"
    assert neighborhood_counts["total_stops"].max() == 163
    assert neighborhood_counts["total_stops"].min() == 6


def test_rq3():
    assert ftn_stops.shape[0] == 60 and ftn_stops.shape[1] == 23
    assert (ftn_stops["Neighborhood"] == DCC).sum() == 29
    assert ftn_stops["distance"].max() == 2475.4797821373586
    assert ftn_stops["distance"].min() == 1328.7226143766661


def main():
    """Runs all 3 dataset tests
    """
    test_rq1()
    test_rq2()
    test_rq3()
    print("All tests passed!")


if __name__ == "__main__":
    main()
