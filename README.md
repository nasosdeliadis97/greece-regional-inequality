Greece Regional Inequality Observatory

An interactive data analysis and public-data storytelling project exploring regional unemployment inequality across Greek NUTS 2 regions using Eurostat data.

The project examines how unemployment differs across Greek regions, how the regional gap changed over time, and which regions experienced the strongest improvement between 2014 and 2025.

Live Website

Live demo:

https://nasosdeliadis97.github.io/greece-regional-inequality/

Project Overview

National unemployment averages can hide important territorial differences.

This project looks below the national level and analyzes unemployment across Greece’s 13 NUTS 2 regions. It combines data collection, cleaning, statistical analysis, SQL querying, R visualizations, and an interactive HTML/CSS/JavaScript microsite.

The final website is designed as a public-data observatory, with an executive brief, key findings, interactive charts, a region explorer, an inequality timeline, rankings, policy interpretation, and data governance notes.

Data Source

The data comes from Eurostat regional statistics.

Dataset used:

tgs00010 — Unemployment rate by NUTS 2 region

The analysis focuses on Greek NUTS 2 regions from 2014 to 2025.

What is NUTS 2?

NUTS stands for Nomenclature of Territorial Units for Statistics.

It is the European Union’s standard regional classification used for comparable regional statistics. In Greece, the NUTS 2 level corresponds to the country’s 13 regions.

Tools and Technologies

* Python
* pandas
* requests
* R
* ggplot2
* SQL
* SQLite
* HTML
* CSS
* JavaScript
* Eurostat API
* Git and GitHub Pages

Workflow

1. Downloaded regional unemployment data from the Eurostat API using Python.
2. Cleaned and filtered the dataset to keep only Greek NUTS 2 regions.
3. Created summary tables and analytical indicators with Python.
4. Built polished visualizations using R and ggplot2.
5. Created a SQLite database and SQL queries for regional analysis.
6. Generated JSON files to power the interactive website.
7. Built a light, Apple-inspired public-data microsite using HTML, CSS and JavaScript.
8. Deployed the website with GitHub Pages.

Project Structure

greece-regional-inequality/
│
├── index.html
├── style.css
├── script.js
│
├── download_data.py
├── analysis.py
├── analysis_r_charts.R
├── sql_analysis.py
├── queries.sql
│
├── create_site_data.py
├── create_region_profiles.py
├── create_timeline_data.py
├── create_official_data.py
│
├── site_data.json
├── region_profiles.json
├── timeline_data.json
├── official_data.json
│
├── greece_regional_unemployment.csv
├── greece_regional_unemployment.xlsx
├── regional_unemployment_change.csv
├── yearly_regional_gap.csv
├── regional_summary.csv
│
├── charts/
│   ├── r_latest_regional_unemployment_ranking.png
│   ├── r_regional_unemployment_trends.png
│   ├── r_regional_unemployment_gap.png
│   ├── r_regional_unemployment_heatmap.png
│   └── r_regional_unemployment_change.png
│
├── requirements.txt
├── .gitignore
└── README.md

Website Features

The interactive website includes:

* executive brief
* key finding cards
* interactive chart switcher
* region-by-region explorer
* mini SVG trend chart
* inequality timeline slider
* regional rankings
* policy interpretation section
* data governance notes
* download center
* chart modal viewer
* smooth transitions and light visual design

Key Analytical Questions

This project answers questions such as:

* Which Greek regions have the highest unemployment?
* Which regions have the lowest unemployment?
* How large is the unemployment gap between regions?
* How did the regional gap change over time?
* Which regions improved the most between 2014 and 2025?
* Which regions experienced the most persistent unemployment pressure?
* What do regional differences imply for public policy?

Visualizations

The project includes five main R charts:

1. Latest regional unemployment ranking
2. Regional unemployment trends by region
3. Regional unemployment gap over time
4. Regional unemployment heatmap
5. Change in unemployment from 2014 to 2025

SQL Analysis

The SQL part of the project explores:

* latest year regional rankings
* average unemployment by region
* yearly regional unemployment gaps
* regions above selected unemployment thresholds
* classification of regions into high, medium and low unemployment
* comparison between the first and latest year

How to Run the Project

1. Create a virtual environment

python3 -m venv .venv

2. Activate the environment

source .venv/bin/activate

3. Install Python dependencies

python -m pip install -r requirements.txt

4. Download the data

python download_data.py

5. Run the Python analysis

python analysis.py

6. Create the R charts

Rscript analysis_r_charts.R

7. Create the SQLite database

python sql_analysis.py

8. Generate website data files

python create_site_data.py
python create_region_profiles.py
python create_timeline_data.py
python create_official_data.py

9. Preview the website locally

python3 -m http.server 8000

Then open:

http://localhost:8000

Main Findings

The analysis shows that unemployment levels vary significantly between Greek regions.

The regional unemployment gap was especially high in the mid-2010s, reflecting the uneven territorial impact of Greece’s economic crisis and recovery period.

By the latest available year, unemployment had declined in all regions, but regional differences remained visible.

Why This Project Matters

Regional inequality is important for public policy because national averages can hide large differences between areas.

This project demonstrates how public regional data can be used to identify territorial disparities, communicate evidence clearly, and support policy-oriented analysis.

Author

Athanasios Deliadis

Political Science graduate transitioning into Data Analysis, with an interest in public data, socioeconomic indicators, political analysis and policy research.