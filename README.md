# AscentLabs-Task1-IPL-Stats-Explorer-

# IPL Stats Explorer - Data Analysis Project

## Project Overview

IPL Stats Explorer is a Python-based Exploratory Data Analysis (EDA) project that analyses Indian Premier League (IPL) match data to identify patterns and insights related to team performance, player achievements, scoring trends, and stadium statistics.

The project uses Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn to process datasets and create meaningful visualizations.

## Objectives

- Identify the most successful IPL team based on total wins.
- Analyse average first-innings scores across different IPL seasons.
- Identify the highest-scoring IPL venues.
- Find the top 10 players with the most Player of the Match awards.
- Visualize cricket statistics using graphs and charts.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Pathlib

## Dataset Description

The project uses two datasets:

### 1. matches.csv

Contains match-level information, including:

- Match ID
- Season
- Teams
- Venue
- Winner
- Player of the Match
- Match Date

### 2. deliveries.csv

Contains ball-by-ball information, including:

- Match ID
- Innings
- Total Runs
- Delivery Details

## Project Structure

```text
IPL-Stats-Explorer/
│
├── ipl_stats_explorer.py
├── matches.csv
├── deliveries.csv
├── README.md
└── .gitignore
```

## Analysis Performed

### 1. Team-wise Wins Analysis

Identifies the top 10 IPL teams based on the total number of matches won.

### 2. Season-wise Scoring Analysis

Calculates and compares average first-innings scores across different IPL seasons.

### 3. Venue-wise Scoring Analysis

Identifies high-scoring IPL venues based on average runs per innings, considering venues with at least 20 innings records.

### 4. Player Performance Analysis

Identifies the top 10 players with the highest number of Player of the Match awards.

## Data Visualizations

The project generates the following visualizations:

1. Top 10 IPL Teams by Total Wins - Bar Chart.
2. Average First Innings Score Across IPL Seasons - Line Chart.
3. Top 10 High-Scoring IPL Venues - Bar Chart.
4. Top 10 Players with Most Player of the Match Awards - Bar Chart.

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/USERNAME/IPL-Stats-Explorer.git
```

### Step 2: Navigate to the Project Directory

```bash
cd IPL-Stats-Explorer
```

### Step 3: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn
```

### Step 4: Run the Python Script

```bash
python ipl_stats_explorer.py
```

Ensure that both CSV datasets are available in the project directory before running the script.

## Key Concepts Demonstrated

- Data loading and preprocessing
- Missing value detection
- Data filtering and grouping
- Data aggregation using sum, mean, and count
- Merging multiple datasets
- Exploratory Data Analysis
- Data visualization
- Python file handling

## Conclusion

IPL Stats Explorer demonstrates the application of Python in analysing real-world cricket datasets and extracting meaningful insights.

The project explores team performance, seasonal scoring trends, venue statistics, and individual player achievements through data analysis and visualization.

## Author

**Satyam Mishra**
