# Video Game Sales Data Analysis (2010+)

An exploratory data analysis (EDA) project focused on analyzing video game sales (`vgsales.csv`) from **2010 onwards** to uncover key market trends, average sales performance, and regional dominance across platforms and genres.

## 📊 Project Overview
This project processes raw video game sales data to filter modern market trends (2010+), clean anomalies, export aggregated datasets, calculate typical sales per title, and generate visual reports highlighting top-performing categories.

## 💡 Executive Summary (2010+)

| Category | Top Performer | Key Metric | Runner-Up |
| :--- | :--- | :--- | :--- |
| **Recommended Platform** | **X360** | **0.54M** typical sales/game *(708 games)* | **PS3** *(0.48M/game)* |
| **Recommended Genre** | **Shooter** | **0.78M** typical sales/game *(401 games)* | **Platform** *(0.45M/game)* |
| **Target Market** | **America** | **1,123.43M** total regional sales | **Europe** *(844.12M)* |

### Key Takeaways:
* **Platform Performance:** **Xbox 360 (X360)** leads in typical per-game sales (`0.54M`), outperforming its closest competitor, **PS3** (`0.48M`).
* **Genre Profitability:** **Shooter** games generate the highest average revenue per release (`0.78M`) despite strong competition (`401` titles), ahead of **Platform** games (`0.45M`).
* **Regional Dominance:** **America** represents the largest consumer base with `1,123.43M` in total sales, followed by **Europe** at `844.12M`.

## 🛠️ Technologies Used
* **Python 3**
* **Pandas:** For data filtering (2010+), cleaning, manipulation, and CSV aggregation.
* **Matplotlib:** For generating bar charts and visual data representations.

## 📁 Repository Structure
* `clean data.py` — Main Python script for data filtering, statistical calculations, and chart generation.
* `vgsales.csv` — Raw dataset containing historical video game sales records.
* `SetaSales.csv` — Cleaned and aggregated sales data output.
* `genreSales.csv` — Aggregated sales data grouped by video game genre.
* `result.txt` — Automated executive summary exporting the top-performing platform, genre, and target market.
* `country.png` — Bar chart visualizing total sales distribution by region/country.
* `genre.png` — Bar chart illustrating sales performance by video game genre.
* `genre_count.png` — Chart displaying the total number of competing games released per genre.
* `sales_by_platform.png` — Bar chart comparing sales across gaming platforms.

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
   git clone https://github.com/sjm-data/Video-sales-games
   ```
2. Navigate to the project directory:
   ```bash
   cd video-games-sales
   ```
3. Install the required libraries:
   ```bash
   pip install pandas matplotlib numpy openpyxl python-dateutil pytz pillow
   ```
4. Run the analysis script:
   ```bash
   python "clean data.py"
   ```
