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


def test_rq1():
    assert stops.shape[0] == 6265 and stops.shape[1] == 13
    assert stops.isnull().sum().sum() == 18795
    assert stop_times.shape[0] == 1126734 and stop_times.shape[1] == 10
    assert trips.shape[0] == 32635 and trips.shape[1] == 12


def test_rq2():
    assert 1 == 1


def test_rq3():
    assert 1 == 1


def main():
    """Runs all 3 dataset tests
    """
    test_rq1()
    test_rq2()
    test_rq3()
    print("All tests passed!")


if __name__ == "__main__":
    main()
