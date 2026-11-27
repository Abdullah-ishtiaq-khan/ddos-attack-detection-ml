
# Machine Learning-Based DDoS Attack Detection and Classification

## Project Description

This project uses traditional Machine Learning algorithms to detect Distributed Denial of Service (DDoS) attacks in network traffic.

The project uses the CIC-IDS2017 dataset and compares four machine learning algorithms:

- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)

The goal is to classify network traffic as either BENIGN or DDoS.

## Dataset

Dataset: CIC-IDS2017

Official download page:
https://www.unb.ca/cic/datasets/ids-2017.html

We use the Friday DDoS CSV file for our initial experiments.

The dataset is not included in this GitHub repository because of its size.

Download the dataset and place the original CSV files inside:

data/MachineLearningCSV/MachineLearningCVE/

## Data Preprocessing

The preprocessing script performs the following tasks:

- Loads the original dataset.
- Removes unnecessary columns.
- Handles missing and infinite values.
- Removes duplicate rows.
- Converts labels into binary values:
  - BENIGN = 0
  - DDoS = 1

The cleaned dataset is saved as:

data/processed/ddos_cleaned.csv

## Project Structure

ddos-attack-detection-ml/
├── data/
├── preprocessing/
│   └── preprocessing.py
├── models/
├── evaluation/
├── results/
├── requirements.txt
└── README.md

## Installation

Install the required libraries:

pip install -r requirements.txt

## Running Preprocessing

Run:

python preprocessing/preprocessing.py


