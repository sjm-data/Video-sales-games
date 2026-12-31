# Video Game Sales Data Analysis

An exploratory data analysis (EDA) project focused on analyzing global video game sales (`vgsales.csv`) to uncover key market trends across platforms, genres, and regions.

## 📊 Project Overview
This project processes raw video game sales data to clean anomalies, calculate summary statistics, and generate visual reports highlighting top-performing categories.

### Key Insights Extracted:
* **Top Platform:** Identifies the gaming platform with the highest total global sales.
* **Top Genre:** Determines the most profitable video game genre.
* **Top Region/Country:** Highlights the region leading in overall sales volume.

## 🛠️ Technologies Used
* **Python 3**
* **Pandas:** For data cleaning, manipulation, and aggregation.
* **Matplotlib:** For generating bar charts and visual data representations.

## 📁 Repository Structure
* `clean data.py` — Main Python script for data cleaning, statistical calculations, and chart generation.
* `vgsales.csv` — Dataset containing historical video game sales records.
* `result.txt` — Automated text summary exporting the top-performing platform, genre, and region.
* `*.png` — Exported bar charts visualizing sales distributions.

## 🚀 How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com
   ```
2. Install the required libraries:
   ```bash
   pip install pandas matplotlib
   ```
3. Run the analysis script:
   ```bash
   python "clean data.py"
   ```
