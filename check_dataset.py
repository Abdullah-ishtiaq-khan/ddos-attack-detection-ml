import pandas as pd

file_path = "data/MachineLearningCSV/MachineLearningCVE/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
df = pd.read_csv(file_path)

df.columns = df.columns.str.strip()  # removes the leading space in " Label"

print("Dataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())
print("\nLabels:")
print(df["Label"].value_counts())
print("\nNaN count:", df.isna().sum().sum())
print("Inf count:", (df.select_dtypes("number") == float("inf")).sum().sum())
print("Duplicate rows:", df.duplicated().sum())