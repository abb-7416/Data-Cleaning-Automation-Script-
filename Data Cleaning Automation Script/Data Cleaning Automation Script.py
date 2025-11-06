#!/usr/bin/env python
# coding: utf-8

# In[1]:


# 🧹 Data Cleaning Automation Script — Jupyter Notebook Version
# -------------------------------------------------------------
# Automatically cleans the HR Employee Attrition dataset

import pandas as pd
import numpy as np
import os

# 1️⃣ Input file path (make sure this CSV is in the same folder as your notebook)
input_file = "WA_Fn-UseC_-HR-Employee-Attrition.csv"

# 2️⃣ Define cleaning function
def clean_data(input_file):
    if not os.path.exists(input_file):
        print("❌ File not found! Check the path and try again.")
        return None

    # Load dataset
    print(f"📂 Loading dataset: {input_file}")
    df = pd.read_csv(input_file)

    print("\n--- 🧾 Basic Info ---")
    print(df.info())

    print("\n--- 🔍 Missing Values (Before Cleaning) ---")
    print(df.isnull().sum())

    # 3️⃣ Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(' ', '_')
        .str.replace('[^a-zA-Z0-9_]', '', regex=True)
    )

    # 4️⃣ Remove duplicates
    before_dupes = df.shape[0]
    df = df.drop_duplicates()
    print(f"\n✅ Removed {before_dupes - df.shape[0]} duplicate rows")

    # 5️⃣ Fill missing values
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].fillna(df[col].mode()[0])
        else:
            df[col] = df[col].fillna(df[col].median())

    print("\n--- 🧮 Missing Values (After Cleaning) ---")
    print(df.isnull().sum())

    # 6️⃣ Remove outliers using IQR
    num_cols = df.select_dtypes(include=np.number).columns
    before_rows = df.shape[0]

    for col in num_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
        df = df[(df[col] >= lower) & (df[col] <= upper)]

    print(f"\n📉 Removed {before_rows - df.shape[0]} outlier rows (using IQR method)")

    # 7️⃣ Save cleaned dataset
    output_file = "cleaned_data.csv"
    df.to_csv(output_file, index=False)
    print(f"\n✅ Cleaned data saved successfully as: {output_file}")

    # 8️⃣ Return cleaned DataFrame
    return df


# 9️⃣ Run cleaning process
cleaned_df = clean_data(input_file)

# 🔟 Display top rows after cleaning
if cleaned_df is not None:
    print("\n--- 🧼 Preview of Cleaned Data ---")
    display(cleaned_df.head())


# In[ ]:




