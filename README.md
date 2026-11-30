
# 📊 Sales Data Analysis & Visualization Program

## 📌 Project Overview

The **Sales Data Analysis & Visualization Program** is a Python-based project designed to analyze sales datasets using Pandas, NumPy, Matplotlib, and Seaborn.

This project allows users to load CSV datasets, explore data, perform data analysis operations, handle missing values, generate descriptive statistics, and visualize sales data through different types of graphs.

It provides a menu-driven interface that makes data analysis simple and interactive.

---

## 🚀 Features

### 1. Load Dataset
- Load datasets from CSV files.
- Read CSV files using Pandas.
- Handle invalid file paths.

### 2. Explore Data
- Display the first 5 rows.
- Display the last 5 rows.
- Display column names.
- Display data types.
- Display basic dataset information.

### 3. DataFrame Operations
- Calculate total sales.
- Find the top 5 products with the highest sales.
- Find the top 5 products with the lowest sales.
- Find the region with the highest sales.
- Calculate total profit for each product.

### 4. Handle Missing Data
- Display missing values.
- Fill missing values with the mean.
- Drop rows containing missing values.
- Replace missing values with a specific value.

### 5. Generate Descriptive Statistics
- Minimum sales.
- Maximum sales.
- Average sales.
- Median sales.
- Standard deviation of sales.

### 6. Data Visualization

Generate different types of visualizations:

- **Bar Plot:** Compare sales across products or categories.
- **Line Plot:** Analyze trends over time.
- **Scatter Plot:** Understand relationships between numerical variables.
- **Pie Chart:** Visualize category-wise sales distribution.
- **Histogram:** Understand the distribution of numerical data.
- **Stack Plot:** Compare sales and profit across regions.

### 7. Save Visualization
- Save generated charts as PNG image files.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |

---

## 📦 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/sales-data-analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd sales-data-analysis
```

### Step 3: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn
```

---

## ▶️ How to Run the Project

Run the Python file using:

```bash
python main.py
```

After running the program, the main menu will appear.

---

## 📋 Main Menu

```text
*************** Data Analysis & Visualization Program ***************

1. Load Dataset
2. Explore Data
3. Perform DataFrame Operations
4. Handle Missing Data
5. Generate Descriptive Statistics
6. Data Visualization
7. Save Visualization
8. Exit

Enter your choice number (1-8):
```

### Example Workflow

1. Select option `1` to load your CSV dataset.
2. Select option `2` to explore the dataset.
3. Select option `3` to perform sales analysis.
4. Select option `4` to handle missing values.
5. Select option `5` to generate descriptive statistics.
6. Select option `6` to create visualizations.
7. Select option `7` to save your generated chart.
8. Select option `8` to exit the program.

---

## 📁 Project Structure

```text
Sales-Data-Analysis/
│
├── main.py
├── README.md
│
├── output.png
├── requirements.txt
│
├── dataset/
│   └── sales_data.csv
│
└── visualizations/
    └── sales_chart.png
```

![Main Menu](output.png)

---

## 📊 Dataset Requirements

The program works with CSV datasets.

Depending on the operation or visualization selected, the dataset may require the following columns:

| Column Name | Description |
|---|---|
| Product | Product name |
| Region | Sales region |
| Sales | Sales amount |
| TotalSales | Total sales amount |
| Profit | Profit amount |
| Quantity | Product quantity |
| Date | Sales date |

**Note:** Column names are case-sensitive. Make sure your CSV contains the columns required for the selected operation.

---

## 📚 Python Libraries

Install all dependencies using:

```bash
pip install -r requirements.txt
```

Create a `requirements.txt` file containing:

```text
pandas
numpy
matplotlib
seaborn
```

---

## 🎯 Learning Objectives

Through this project, you can learn:

- Python Object-Oriented Programming (OOP).
- Creating classes and objects.
- Working with CSV files.
- Data cleaning and preprocessing.
- Pandas DataFrame operations.
- Handling missing values.
- Descriptive statistical analysis.
- Data visualization techniques.
- Creating interactive menu-driven applications.

---

## 🔮 Future Improvements

- Add an interactive graphical user interface (GUI).
- Add advanced data filtering options.
- Support Excel files.
- Add automated sales reports.
- Improve error handling and input validation.
- Add more advanced statistical visualizations.

---

## 👨‍💻 Author

**Your Name**

Python | Data Analysis | Data Visualization

---

## 📄 License

This project is created for educational and learning purposes.

Feel free to explore, modify, and improve the project.
