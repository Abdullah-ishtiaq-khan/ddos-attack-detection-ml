import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

DATA_PATH = "data/MachineLearningCSV/MachineLearningCVE/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
CLEANED_PATH = "data/processed/ddos_cleaned.csv"


def load_and_clean(path=DATA_PATH):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()

    df = df.drop(columns=["Fwd Header Length.1"], errors="ignore")
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.dropna()
    df = df.drop_duplicates()

    df["Label"] = (df["Label"] != "BENIGN").astype(int)
    return df


def get_splits(test_size=0.2, random_state=42, scale=False):
    if os.path.exists(CLEANED_PATH):
        df = pd.read_csv(CLEANED_PATH)
    else:
        df = load_and_clean()

    X = df.drop(columns=["Label"])
    y = df["Label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size,
        stratify=y, random_state=random_state
    )

    if scale:
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)

    return X_train, X_test, y_train, y_test


if __name__ == "__main__":
    df = load_and_clean()

    print("Clean shape:", df.shape)
    print(df["Label"].value_counts())

    os.makedirs("data/processed", exist_ok=True)
    df.to_csv(CLEANED_PATH, index=False)

    print("\nCleaned dataset saved successfully!")
    print("Saved at:", CLEANED_PATH)