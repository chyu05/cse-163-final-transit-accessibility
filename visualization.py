""""
Charlie Yu
CSE 163 AD
This program creates plotly visualizations for the data computed in code.py
that are exported as .html and .png files.
"""

import pandas as pd
import geopandas as gpd
import plotly.express as pe
# kaleido required for exporting as png

# read data
stops = pd.read_csv("data/raw_data/stops.txt")
trips = pd.read_csv("data/raw_data/trips.txt")
stop_times = pd.read_csv("data/raw_data/stop_times.txt")
neighborhoods = gpd.read_file(
    "data/raw_data/neighborhood_map_layers.geojson")
frequent = gpd.read_file(
    "data/raw_data/STPTE.geojson")

# check for duplicate stop names
stop_frequency = pd.read_csv("data/stop_frequency_combined.csv")
dupe_checker = []
for i in stop_frequency["stop_name"]:
    if i not in dupe_checker:
        dupe_checker.append(i)
    else:
        dupe_checker.append(f"{i} (2)")
stop_frequency["stop_name2"] = dupe_checker

# plot most and least arrivals bar plot
rq1 = pe.bar(
    pd.concat([
        stop_frequency.head(20).assign(category="Most"),
        stop_frequency.tail(20).sort_values(
            by="total_arrivals", ascending=True
        ).assign(category="Least")
    ]),
    x="stop_name2", y="total_arrivals", color="category",
    facet_col="category", hover_data={"category": False},
    color_discrete_map={"Most": "orange", "Least": "cyan"},
    title="20 Bus Stops with the Most and Least Scheduled Arrivals",
    labels={"stop_name2": "Bus Stop",
            "total_arrivals": "Number of Scheduled Arrivals",
            "category": ""},
    facet_col_spacing=0.08
)
rq1.update_layout(
    showlegend=False, title_x=0.5
)
rq1.update_xaxes(tickangle=-90, matches=None)
rq1.update_yaxes(title="Number of Scheduled Arrivals", matches=None)
rq1.layout.annotations[0].text = "Most Scheduled Arrivals"
rq1.layout.annotations[1].text = "Least Scheduled Arrivals"
rq1.write_html("bus-arrivals-comparison.html")
rq1.write_image("bus-arrivals-comparison.png", width=2000, height=1000)

# plot stop distribution scatter plot
most_arrivals = stop_frequency.head(20)
least_arrivals = stop_frequency.tail(20)
normal_stops = stops[
    ~stops["stop_name"].isin(most_arrivals["stop_name"]) &
    ~stops["stop_name"].isin(least_arrivals["stop_name"])
]
rq2 = pe.scatter(
    normal_stops,
    x="stop_lon", y="stop_lat", opacity=0.5,
    color_discrete_sequence=["black"], hover_name="stop_name",
    hover_data={"stop_lon": False, "stop_lat": False}
)
rq2.update_traces(marker=dict(size=3))
rq2.add_scatter(
    x=stop_frequency.head(20)["stop_lon"],
    y=stop_frequency.head(20)["stop_lat"],
    mode="markers", marker=dict(color="orange", size=12),
    name="Top 20 stops by # of arrivals",
    text=stop_frequency.head(20)["stop_name2"],
    hovertemplate="%{text}<extra></extra>"
)
rq2.add_scatter(
    x=stop_frequency.tail(20)["stop_lon"],
    y=stop_frequency.tail(20)["stop_lat"],
    mode="markers", marker=dict(color="cyan", size=12),
    name="Bottom 20 stops by # of arrivals",
    text=stop_frequency.tail(20)["stop_name2"],
    hovertemplate="%{text}<extra></extra>"
)
rq2.update_layout(
    width=1000, height=800, title="Bus Stop Distribution",
    xaxis_title="Longitude", yaxis_title="Latitude"
)
rq2.update_xaxes(showgrid=True)
rq2.update_yaxes(showgrid=True)
rq2.write_html("bus-stop-distribution.html")
rq2.write_image("bus-stop-distribution.png")

# plot stops that aren't within 1/4 mile of an FTN
ftn_stops = pd.read_csv("data/ftn_stops.csv")
overlap_most_arrivals_stops = []
overlap_least_arrivals_stops = []
for i in ftn_stops["stop_name"]:
    if i in most_arrivals["stop_name"].values:
        overlap_most_arrivals_stops.append(i)
    if i in least_arrivals["stop_name"].values:
        overlap_least_arrivals_stops.append(i)
overlap_most = ftn_stops[ftn_stops["stop_name"].isin(
    overlap_most_arrivals_stops)]
overlap_least = ftn_stops[ftn_stops["stop_name"].isin(
    overlap_least_arrivals_stops)]
rq2.add_scatter(
    x=ftn_stops["stop_lon"], y=ftn_stops["stop_lat"],
    mode="markers", marker=dict(color="limegreen", size=12),
    name="Not within 1/4mi of an FTN", text=ftn_stops["stop_name"],
    hovertemplate="%{text}<extra></extra>"
)
rq2.add_scatter(
    x=overlap_most["stop_lon"], y=overlap_most["stop_lat"],
    mode="markers", marker=dict(color="mediumpurple", size=12),
    name="In top 20 arrivals & not within 1/4mi of an FTN",
    text=ftn_stops["stop_name"], hovertemplate="%{text}<extra></extra>"
)
rq2.add_scatter(
    x=overlap_least["stop_lon"], y=overlap_least["stop_lat"],
    mode="markers", marker=dict(color="red", size=12),
    name="In bottom 20 arrivals & not within 1/4mi of an FTN",
    text=ftn_stops["stop_name"], hovertemplate="%{text}<extra></extra>"
)
rq2.update_layout(
    title="Bus Stop Distribution",
    xaxis_title="Longitude", yaxis_title="Latitude"
)
rq2.write_html("ftn-stop-distribution.html")
rq2.write_image("ftn-stop-distribution.png")
