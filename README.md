# E-commerce Sales Analysis using Python

## Project Overview
This beginner-friendly data analytics project analyzes sample e-commerce sales data using Python, Pandas, and Matplotlib.

## Objectives
- Calculate total revenue and units sold.
- Find revenue by product category.
- Identify the top 5 products by revenue.
- Compare sales across cities.
- Visualize monthly revenue and category-wise performance.

## Tools & Technologies
- Python
- Pandas
- Matplotlib
- CSV dataset

## Project Structure
```text
ecommerce-sales-analysis/
├── data/
│   └── sales_data.csv
├── outputs/                 # Charts are created here when the program runs
├── main.py
├── requirements.txt
└── README.md
```

## How to Run
1. Download or clone this repository.
2. Open the project folder in VS Code or Jupyter-compatible terminal.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the project:
   ```bash
   python main.py
   ```
5. View the charts in the `outputs` folder.

## Dataset Columns
- `Date`: order date
- `Product_ID`: product identifier
- `Product`: product name
- `Category`: product category
- `Unit_Price`: price per unit in INR
- `Quantity`: units purchased
- `City`: customer city

## Key Analysis Questions
1. What is the total sales revenue?
2. Which category generates the highest revenue?
3. Which five products generate the most revenue?
4. Which city contributes the most revenue?
5. How does revenue change month by month?

## Note
The included dataset is sample data created for learning and portfolio practice. It does not represent real business transactions.
