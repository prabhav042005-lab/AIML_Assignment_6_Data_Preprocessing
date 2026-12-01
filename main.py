
# AIML Assignment 6
# Basic Data Preprocessing
# Dataset: UCI Adult Income Dataset

import pandas as pd
from sklearn.preprocessing import MinMaxScaler, LabelEncoder

# Step 1: Download and load the dataset

url = "https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data"

columns = [
    "age", "workclass", "fnlwgt", "education",
    "education_num", "marital_status", "occupation",
    "relationship", "race", "sex", "capital_gain",
    "capital_loss", "hours_per_week", "native_country",
    "income"
]

df = pd.read_csv(
    url,
    names=columns,
    skipinitialspace=True,
    na_values="?"
)

print("FIRST FIVE RECORDS:")
print(df.head())

print("\nOriginal Dataset Shape:", df.shape)

# Step 2: Identify missing values

print("\nMISSING VALUES BEFORE PROCESSING:")
print(df.isnull().sum())

# Step 3: Handle missing values

numerical_cols = df.select_dtypes(
    include=["int64", "float64"]
).columns

for col in numerical_cols:
    df[col] = df[col].fillna(df[col].median())

categorical_cols = df.select_dtypes(
    include=["object", "category"]
).columns

for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

print("\nMISSING VALUES AFTER PROCESSING:")
print(df.isnull().sum())

# Step 4: Encode categorical variables

df_encoded = pd.get_dummies(
    df,
    columns=categorical_cols.drop("income").tolist(),
    dtype=int
)

df_encoded["income"] = LabelEncoder().fit_transform(
    df_encoded["income"]
)

print("\nDATASET AFTER ENCODING:")
print(df_encoded.head())

# Step 5: Normalize numerical features

numeric_features = [
    "age", "fnlwgt", "education_num",
    "capital_gain", "capital_loss",
    "hours_per_week"
]

scaler = MinMaxScaler()

df_encoded[numeric_features] = scaler.fit_transform(
    df_encoded[numeric_features]
)

print("\nDATASET AFTER NORMALIZATION:")
print(df_encoded.head())

# Step 6: Save processed dataset

df_encoded.to_csv(
    "adult_income_processed.csv",
    index=False
)

print("\nProcessed dataset saved successfully!")
print("Final Dataset Shape:", df_encoded.shape)
