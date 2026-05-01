import pandas as pd

def load_data():
    df = pd.read_excel("data/HR-Employee-Attrition.xlsx")
    df.columns = df.columns.str.strip()
    return df

def preprocess(df):
    df['AttritionFlag'] = df['Attrition'].map({'Yes': 1, 'No': 0})
    return df

def attrition_rate(df):
    return round(df['AttritionFlag'].mean() * 100, 2)