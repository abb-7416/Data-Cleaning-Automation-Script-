# 🧹 Data Cleaning Automation Script — Python Project

## 🎯 Objective
Automate data cleaning tasks such as handling duplicates, missing values, and outliers in a CSV dataset.

## 🧰 Tools Used
- **Python 3**
- **Pandas** — for data manipulation
- **NumPy** — for numerical operations
- **argparse** — for command-line input
- **os** — for file handling

## 🧱 Features
✅ Removes duplicate rows  
✅ Fills missing values (median for numbers, mode for strings)  
✅ Standardizes column names (lowercase, underscores)  
✅ Removes outliers using IQR  
✅ Saves cleaned output to `cleaned_data.csv`

## 🧩 How It Works
1. The user provides an input CSV file path:
   ```bash
   python data_cleaner.py --input raw_data.csv

**Script automatically:**
Loads data into a Pandas DataFrame
Cleans column names
Removes duplicates and fills missing data
Detects and removes outliers
Saves final cleaned dataset

**📂 Input and Output Files**
File	Description
raw_data.csv	Original messy dataset
cleaned_data.csv	Cleaned and standardized dataset
data_cleaner.py	Automation script
**🧪 Example Dataset**

**You can download the Employee Attrition Dataset from Kaggle:
🔗 Employee Attrition Dataset
**
**🎓 Learning Outcome**

Learn how to use Pandas for real-world data cleaning.
Automate data preprocessing pipelines.
Gain experience with command-line arguments and file handling in Python.


---

### ✅ Output Example (After Running Script)

**--- Missing Values Before Cleaning ---**
Age 5
Department 3
Salary 2
dtype: int64

Removed 10 duplicate rows

**--- Missing Values After Cleaning ---**
Age 0
Department 0
Salary 0
dtype: int64

✅ Cleaned data saved to: cleaned_data.csv

**--- The End ---**
