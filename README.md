# Transit Accessibility in Seattle
Final Project for CSE 163

## Dependencies
This project runs in Python, and requires the following libraries (matplotlib and seaborn for EDA):
* pandas
* geopandas
* matplotlib
* seaborn
* plotly
* kaleido

## Datasets used
* https://kingcounty.gov/en/dept/metro/rider-tools/mobile-and-web-apps#gtfs-feed – stops.txt, stop_times.txt, trips.txt
* https://data-seattlecitygis.opendata.arcgis.com/datasets/SeattleCityGIS::seattle-neighborhoods-top-50-american-community-survey-data/about - GeoJSON
* https://data.seattle.gov/dataset/Frequent-Transit-Network/rufp-nuev/about_data - GeoJSON

## Instructions
* Download the python files and specified dataset files and place them in data/raw_data/
* Rename the GeoJSON files to "neighborhood_map_layers.geojson" and "STPTE.geojson"
* Run these commands in the repository folder:
```
python code.py
python visualization.py
```
Optional:
```
python code-test.py
python eda.py
python eda-test.py
```

## Python file descriptions:
* code.py: 
* code-test.py: Test file for code.py
* eda.py: Exploratory Data Analysis that cleans the data and plots two graphs
* eda-test.py: Test file for EDA
* visualization.py: Creates and saves visualizations of the three research questions for this project (saved as .html and .png).

A description of each submitted file that is relevant to running your project. All .py files must have descriptions in the README.md.