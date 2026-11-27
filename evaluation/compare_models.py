import os
import pandas as pd
import matplotlib.pyplot as plt

RESULT_FILES = [
    "decision_tree_results.csv",
    "random_forest_results.csv",
    "knn_results.csv",
    "svm_results.csv",
]


def main():
    frames = [pd.read_csv(os.path.join("results", f)) for f in RESULT_FILES]
    df = pd.concat(frames, ignore_index=True)

    df.to_csv("results/final_comparison.csv", index=False)
    print(df.to_string(index=False))

    ax = df.set_index("Model")[["Accuracy", "Precision", "Recall", "F1-score"]].plot(
        kind="bar", figsize=(12, 6)
    )
    ax.set_title("Performance Comparison of Four ML Algorithms")
    ax.set_ylabel("Score")
    ax.set_ylim(0.99, 1.001)
    ax.grid(axis="y", alpha=0.3)
    plt.xticks(rotation=0)
    plt.legend(loc="lower right")
    plt.savefig("results/final_model_comparison.png", dpi=300, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    main()