# ISM2411 Capstone - Retail Store Sales Analysis

## Video Presentation
[![Watch my presentation](https://img.youtube.com/vi/9Wk--tw6RmQ/0.jpg)](https://youtu.be/9Wk--tw6RmQ)

**Author:** Haylee Jones

## Project Overview
This project analyzes retail store sales throughout 2025 using python. The goal is to find sales trends and give recommendations that could help the business improve its sales.

## Business Questions
1. Which product category generates the most revenue?
2. Which months have the highest and lowest sales revenue?
3. Which region generates the highest average revenue per sales record?

## Key Findings
- Total revenue was $2,027,118.34.
- A total of 16,528 units were sold.
- Electronics generated the highest revenue at $830,518.13.
- December had the highest monthly revenue at $216,243.15.
- West had the highest average revenue per sales record at $482.75.

## Data Cleaning
The original dataset contained 5,000 rows. After removing duplicates, invalid dates, returns, and unrealisitc quantities, 4,747 rows were left. Missing quantities were replaced with the median, and missing regions were labeled as Unknown.

## How to Run
1. Clone or download this repository.
2. Install the required libraries using 'python3 -m pip install pandas matplotlib seaborn'.
3. Open the project folder in VS Code.
4. Run 'python3 capstone_retail.py' in the terminal.
5. Close each graph window to allow the program to finish.

## Project Files
- `capstone_retail.py` - Python analysis
- `data/` - Original and cleaned datasets
- `charts/` - Three graphs showing the findings 
- `retail_sales_report.pdf` - Final project report

## AI Disclosure
Used AI to help understanding project, and re-explain some code and debugging. 