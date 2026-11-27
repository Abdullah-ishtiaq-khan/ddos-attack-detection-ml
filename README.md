# Machine Learning-Based DDoS Attack Detection and Classification

## Project Description

This project uses traditional Machine Learning algorithms to detect Distributed Denial of Service (DDoS) attacks in network traffic.

The project uses the CIC-IDS2017 dataset and compares four Machine Learning algorithms:

- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)

The main goal is to classify network traffic as either BENIGN or DDoS.

The project also evaluates how well trained models detect different attack types that were not included in the initial training dataset.

## Dataset

**Dataset:** CIC-IDS2017

**Official download page:**  
https://www.unb.ca/cic/datasets/ids-2017.html

Download the `MachineLearningCSV.zip` file from the official dataset page.

The project uses the Friday Working Hours Afternoon DDoS dataset for initial training and evaluation.

Additional CIC-IDS2017 files are used for unseen-attack testing, including Wednesday attacks and Friday PortScan traffic.

Extract the downloaded ZIP file and place the CSV files inside:

`data/MachineLearningCSV/MachineLearningCVE/`

The original and cleaned datasets are excluded from this GitHub repository because of their size.

## Data Preprocessing

The preprocessing script performs the following tasks:

- Loads the original Friday DDoS dataset.
- Removes whitespace from column names.
- Drops the duplicated `Fwd Header Length.1` column.
- Handles missing and infinite values.
- Removes duplicate rows.
- Converts labels into binary values:
  - BENIGN = 0
  - DDoS = 1

The cleaned dataset is saved as:

`data/processed/ddos_cleaned.csv`

The original and cleaned datasets are excluded from GitHub.

## Machine Learning Algorithms

Four algorithms are implemented and evaluated:

1. Decision Tree
2. Random Forest
3. K-Nearest Neighbors (KNN)
4. Support Vector Machine (SVM)

KNN and SVM use feature scaling. Smaller stratified training samples are used for KNN and SVM to reduce computational requirements.

## Model Evaluation

The models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- False Positive Rate (FPR)
- False Negative Rate (FNR)

False positive and false negative rates are calculated for each model using the Friday held-out test set.

## Additional Experiments

### 1. Model Comparison

Compares the performance of all four algorithms and generates a comparison table and graph.

### 2. Unseen-Attack Testing

Models trained using Friday DDoS and BENIGN traffic are tested against different attack types from other CIC-IDS2017 files, including:

- DoS Hulk
- DoS GoldenEye
- DoS slowloris
- DoS Slowhttptest
- Heartbleed
- PortScan

This experiment evaluates how well the models generalize to attack types not used during training.

The unseen-attack dataset is limited to a maximum of 20,000 rows per label to keep computational requirements manageable, particularly for KNN and SVM.

The experiment reports attack-specific recall and false positive rate.

### 3. Random Forest Feature Importance

Identifies and visualizes the 15 most important network traffic features used by the Random Forest classifier.

## Project Structure

```text
ddos-attack-detection-ml/
│
├── data/
│   ├── MachineLearningCSV/
│   │   └── MachineLearningCVE/
│   └── processed/
│
├── preprocessing/
│   ├── __init__.py
│   └── preprocessing.py
│
├── evaluation/
│   ├── __init__.py
│   ├── compare_models.py
│   └── unseen_attack.py
│
├── results/
│   ├── decision_tree_confusion_matrix.png
│   ├── decision_tree_results.csv
│   ├── decision_tree_vs_random_forest.png
│   ├── error_rates.csv
│   ├── final_comparison.csv
│   ├── final_model_comparison.png
│   ├── knn_confusion_matrix.png
│   ├── knn_results.csv
│   ├── random_forest_confusion_matrix.png
│   ├── random_forest_feature_importance.png
│   ├── random_forest_results.csv
│   ├── svm_confusion_matrix.png
│   ├── svm_results.csv
│   ├── unseen_attack_comparison.png
│   └── unseen_attack_results.csv
│
├── model_experiments.ipynb
├── test_preprocessing.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

**Python version:** Python 3.10

Clone the repository:

```bash
git clone https://github.com/Abdullah-ishtiaq-khan/ddos-attack-detection-ml.git
```

Navigate into the project directory:

```bash
cd ddos-attack-detection-ml
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Running the Project

### Step 1: Download the Dataset

Download `MachineLearningCSV.zip` from the official CIC-IDS2017 website.

Extract it and place the CSV files inside:

`data/MachineLearningCSV/MachineLearningCVE/`

### Step 2: Run Preprocessing

```bash
python preprocessing/preprocessing.py
```

This generates the cleaned dataset:

`data/processed/ddos_cleaned.csv`

### Step 3: Run the Machine Learning Experiments

Open `model_experiments.ipynb` in Jupyter Notebook or VS Code.

Restart the kernel and run the notebook cells in order to:

- Load and prepare the dataset.
- Train the four Machine Learning models.
- Evaluate model performance.
- Generate confusion matrices.
- Calculate false positive and false negative rates.
- Compare the four algorithms.
- Generate Random Forest feature importance.

### Step 4: Run Model Comparison

```bash
python evaluation/compare_models.py
```

### Step 5: Run Unseen-Attack Testing

```bash
python -m evaluation.unseen_attack
```

## Results

All generated result files, graphs, and evaluation tables are stored in the `results/` directory.

These include:

- Individual model evaluation results.
- Confusion matrices for all four algorithms.
- False positive and false negative rate results.
- Final model comparison table and graph.
- Unseen-attack comparison results.
- Random Forest feature-importance graph.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Jupyter Notebook