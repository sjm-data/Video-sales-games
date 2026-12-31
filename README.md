# Video Game Sales Data Analysis

An exploratory data analysis (EDA) project focused on analyzing global video game sales (`vgsales.csv`) to uncover key market trends across platforms, genres, game counts, and regions.

## 📊 Project Overview
This project processes raw video game sales data to clean missing or anomalous records, export aggregated datasets, calculate summary statistics, and generate visual reports highlighting top-performing categories.

### Key Insights Extracted:
* **Top Platform:** Identifies the gaming platform with the highest total global sales.
* **Top Genre:** Determines the most profitable video game genre and tracks game counts per genre.
* **Top Region/Country:** Highlights the region leading in overall sales volume.

## 🛠️ Technologies Used
* **Python 3**
* **Pandas:** For data cleaning, manipulation, and CSV aggregation.
* **Matplotlib:** For generating bar charts and visual data representations.

## 📁 Repository Structure
* `clean data.py` — Main Python script for data cleaning, statistical calculations, and chart generation.
* `vgsales.csv` — Raw dataset containing historical video game sales records.
* `SetaSales.csv` — Cleaned and aggregated sales data output.
* `genreSales.csv` — Aggregated sales data grouped by video game genre.
* `result.txt` — Automated text summary exporting the top-performing platform, genre, and region.
* `country.png` — Bar chart visualizing total sales distribution by region/country.
* `genre.png` — Bar chart illustrating total sales by video game genre.
* `genre_count.png` — Chart displaying the total number of games released per genre.
* `sales_by_platform.png` — Bar chart comparing global sales across gaming platforms.

## 📈 Visualizations

### Sales by Platform
![Sales by Platform](sales_by_platform.png)

### Sales by Genre
![Sales by Genre](genre.png)

### Game Count by Genre
![Genre Count](genre_count.png)

### Sales by Country/Region
![Sales by Country](country.png)

## 🚀 How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com
   ```
2. Navigate to the project directory:
   ```bash
   cd video-games-sales
   ```
3. Install the required libraries:
   ```bash
   pip install pandas matplotlib
   ```
4. Run the analysis script:
   ```bash
   python "clean data.py"
   ```
