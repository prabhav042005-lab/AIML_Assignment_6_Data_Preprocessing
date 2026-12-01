
# AIML Assignment 6 - Basic Data Preprocessing

## Aim
To download a real-world dataset from the UCI Machine Learning Repository and perform basic data preprocessing using Python.

## Learning Objectives
- Load a real-world dataset into Pandas.
- Identify and handle missing values.
- Encode categorical data into numerical form.
- Normalize numerical features.
- Save the processed dataset for further machine learning tasks.

## Dataset Information

**Dataset Name:** UCI Adult Income Dataset

**Dataset Source:** UCI Machine Learning Repository

**Dataset URL:**
https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data

The dataset contains information about individuals, including age, education, occupation, working hours, and income.

## Libraries Used

- Pandas
- NumPy
- Scikit-learn

## Preprocessing Steps

### 1. Dataset Loading
Loaded the UCI Adult Income dataset using Pandas.

### 2. Missing Value Detection
Identified missing values using `isnull().sum()`.

### 3. Missing Value Handling
- Numerical missing values are replaced using median.
- Categorical missing values are replaced using mode.

### 4. Categorical Encoding
- One-Hot Encoding using `pd.get_dummies()`.
- Label Encoding using `LabelEncoder()` for the income column.

### 5. Normalization
Applied Min-Max Scaling using `MinMaxScaler()` to scale numerical features between 0 and 1.

### 6. Dataset Export
Saved the processed dataset as `adult_income_processed.csv`.

## Project Structure

```text
AIML_Assignment_6_Data_Preprocessing/
|
|-- main.py
|-- README.md
```

## Installation

Install the required libraries using:

```bash
python -m pip install pandas numpy scikit-learn
```

## Execution

Run the Python program in VS Code terminal:

```bash
python main.py
```

## Expected Output

The program displays:
- First five records of the dataset.
- Missing values before processing.
- Missing values after processing.
- Encoded categorical data.
- Normalized numerical data.
- Successful CSV file generation.

## Output File

`adult_income_processed.csv`

This file is generated automatically in the project folder after execution. It is not included in the GitHub submission.

## Conclusion

Successfully performed basic data preprocessing on the UCI Adult Income dataset using Python. Missing values were handled, categorical variables were encoded, numerical features were normalized, and the processed dataset was saved as a CSV file.

## Author

**Name:** Ishwari Arun Takalkar

**Branch:** B.Tech Computer Science and Engineering

**University:** MIT ADT University, Pune

**Assignment:** 6
