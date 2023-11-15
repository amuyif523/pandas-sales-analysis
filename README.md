Project 1: Pandas Sales Data Exploration
🎯 Focus: Data cleaning, analysis, and visualization using Pandas.

This project serves as a practical, hands-on introduction to data analysis. We start with a messy, raw dataset of sales records from an electronics store in Addis Ababa. The goal is to clean the data, prepare it for analysis, and then use Pandas and data visualization libraries to answer key business questions.

📂 Project Structure:

<pre>
01-Pandas-Data-Exploration/
├── data/
│   └── sales_data.csv
├── images/
│   ├── product_distribution.png
│   └── sales_by_month.png
├── notebooks/
│   └── data_analysis.ipynb
├── generate_data.py
├── requirements.txt
└── README.md
</pre>

🛠️ Step-by-Step Guide
1. Environment Setup

Create a virtual environment: python -m venv venv

Activate it:

Windows: venv\Scripts\activate

macOS/Linux: source venv/bin/activate

Install dependencies: pip install -r requirements.txt

(Optional) Generate your own data: python generate_data.py

2. Data Analysis in Jupyter

All the analysis is performed in the notebooks/data_analysis.ipynb file. The notebook follows these key phases:

Loading Data: The raw sales_data.csv is loaded into a Pandas DataFrame.

Initial Inspection: Using .head(), .info(), and .isnull().sum() to understand the initial state of the data.

Data Cleaning:

Removing all rows with NaN values.

Filtering out erroneous rows that contain text headers.

Converting Quantity Ordered, Price Each, and Order Date columns to their correct data types (numeric and datetime).

Feature Engineering:

Creating a Sales column to calculate revenue per transaction.

Creating a Month column to enable time-based analysis.

Creating a City column by extracting it from the Purchase Address.

3. Key Questions Answered

The analysis focuses on answering three main business questions:

What was the best month for sales?

Method: Grouping the data by the Month column and summing the Sales.

Result: A bar chart visualizing total sales for each month of the year.

Which products sold the most?

Method: Grouping by Product and summing the Quantity Ordered.

Result: A horizontal bar chart ranking the most popular products by units sold.

Which city (sub-city) had the highest sales?

Method: Grouping by the extracted City and summing the Sales.

Result: A bar chart showing the total revenue generated from each sub-city in Addis Ababa.

💡 Key Concepts Learned
Pandas DataFrame Manipulation: Loading, cleaning, and transforming data.

Feature Engineering: Creating new, insightful columns from existing data.

Data Aggregation: Using .groupby() to summarize and analyze data effectively.

Data Visualization: Using matplotlib and seaborn to create clear, informative charts that communicate findings.