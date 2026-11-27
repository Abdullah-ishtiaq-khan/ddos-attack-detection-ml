import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

from preprocessing.preprocessing import get_splits

BASE = "data/MachineLearningCSV/MachineLearningCVE/"
UNSEEN_FILES = [
    BASE + "Wednesday-workingHours.pcap_ISCX.csv",
    BASE + "Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv",
]
MAX_PER_LABEL = 20000  # cap rows per label so KNN/SVM prediction stays fast


def load_unseen(columns):
    frames = []
    for path in UNSEEN_FILES:
        df = pd.read_csv(path)
        df.columns = df.columns.str.strip()
        df = df.drop(columns=["Fwd Header Length.1"], errors="ignore")
        df = df.replace([np.inf, -np.inf], np.nan).dropna().drop_duplicates()
        frames.append(df)
    df = pd.concat(frames, ignore_index=True)

    parts = [g.sample(min(len(g), MAX_PER_LABEL), random_state=42)
             for _, g in df.groupby("Label")]
    df = pd.concat(parts, ignore_index=True)

    labels = df["Label"]
    X = df[columns]
    return X, labels


def subsample(X, y, n):
    X_s, _, y_s, _ = train_test_split(X, y, train_size=n, stratify=y, random_state=42)
    return X_s, y_s


def main():
    X_train, _, y_train, _ = get_splits()
    X_unseen, labels = load_unseen(X_train.columns)

    print("Unseen test set composition:")
    print(labels.value_counts(), "\n")

    scaler = StandardScaler().fit(X_train)
    Xs_train = scaler.transform(X_train)
    Xs_unseen = scaler.transform(X_unseen)

    # name: (model, use_scaled_data, n_train or None for full data)
    models = {
        "Decision Tree": (DecisionTreeClassifier(random_state=42), False, None),
        "Random Forest": (RandomForestClassifier(n_estimators=100, n_jobs=-1, random_state=42), False, None),
        "KNN": (KNeighborsClassifier(n_neighbors=5, n_jobs=-1), True, 50000),
        "SVM": (SVC(kernel="linear", random_state=42), True, 30000),
    }

    benign_mask = labels == "BENIGN"
    attack_types = [l for l in labels.unique() if l != "BENIGN"]

    rows = []
    for name, (model, scaled, n_train) in models.items():
        print(f"Running {name} ...")
        Xtr, Xte = (Xs_train, Xs_unseen) if scaled else (X_train, X_unseen)
        ytr = y_train
        if n_train:
            Xtr, ytr = subsample(Xtr, ytr, n_train)

        model.fit(Xtr, ytr)
        pred = model.predict(Xte)

        row = {"Model": name}
        for attack in attack_types:
            mask = labels == attack
            row[f"Recall: {attack}"] = (pred[mask.values] == 1).mean()
        row["False positive rate"] = (pred[benign_mask.values] == 1).mean()
        rows.append(row)

    results = pd.DataFrame(rows)
    os.makedirs("results", exist_ok=True)
    results.to_csv("results/unseen_attack_results.csv", index=False)
    print("\n", results.round(4).to_string(index=False))

    # chart: recall per unseen attack type for each model
    recall_cols = [c for c in results.columns if c.startswith("Recall: ")]
    ax = results.set_index("Model")[recall_cols].rename(
        columns=lambda c: c.replace("Recall: ", "")
    ).plot(kind="bar", figsize=(13, 6))
    ax.set_title("Detection of Unseen Attacks (trained on Friday DDoS only)")
    ax.set_ylabel("Recall")
    ax.set_ylim(0, 1.05)
    ax.grid(axis="y", alpha=0.3)
    plt.xticks(rotation=0)
    plt.legend(loc="lower right")
    plt.savefig("results/unseen_attack_comparison.png", dpi=300, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    main()