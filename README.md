# 📊 Sales Data Analysis using Python (Pandas)

## 📌 Objective

The goal of this project is to analyze sales data from a CSV file using Python and extract meaningful insights using data analysis and visualization techniques.

---

## 🛠 Tools & Technologies

* Python
* Pandas
* Matplotlib
* Kaggle Dataset (Sample Sales Data)

---

## 📁 Project Structure

```
task5-data-analysis/
│
├── analysis.py      # Main Python script
├── sales.csv        # Dataset used for analysis
└── README.md        # Project documentation
```

---

## 📊 Steps Performed

### 1. Data Loading

* Loaded CSV file using Pandas
* Handled encoding issues (`latin1`) for real-world dataset compatibility

### 2. Data Cleaning

* Removed missing values
* Converted date column into proper datetime format

### 3. Data Analysis

* Calculated total sales
* Analyzed sales by product
* Analyzed sales by region
* Generated monthly sales trends

### 4. Data Visualization

* Bar chart for product-wise sales
* Pie chart for region-wise sales
* Line chart for monthly sales trends

---

## 📈 Key Insights

* Identified top-performing products based on total sales
* Determined highest revenue-generating region
* Observed sales trends over time (monthly analysis)
* Calculated average sales value

---

## ▶️ How to Run

1. Install required libraries:

```
pip install pandas matplotlib kagglehub
```

2. Run the script:

```
python analysis.py
```

---

## ⚠️ Important Notes

* The dataset is automatically downloaded using KaggleHub
* A cleaned copy of the dataset is saved locally as `sales.csv`
* The script dynamically detects column names (works with different datasets)

---

## 💡 Conclusion

This project demonstrates how to perform basic data analysis using Pandas and visualize results effectively. It also handles real-world issues like encoding and varying dataset structures.

---

#
