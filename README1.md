# CSS Team 9: Reddit Social Analysis

![Project Status](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Course](https://img.shields.io/badge/Course-CSS_2025_NaUKMA-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## 📄 Project Overview

This repository hosts the **Computational Social Science (CSS)** research project conducted by **Team 9** for the 2025 course at **NaUKMA**.

The project focuses on mining and analyzing large-scale social data from Reddit. By leveraging high-performance data engineering tools and statistical analysis, we investigate social dynamics, user engagement patterns, and discourse trends within specific communities.

The repository is divided into two main components:
1.  **The Engineering Pipeline**: A robust toolset for extracting data from terabyte-scale compressed archives.
2.  **The Analysis Core**: A comprehensive EDA notebook interpreting the social data.
 
---


## 🛠 Data Engineering Pipeline

To support the analysis, we developed a custom extraction engine capable of processing Reddit's Zstandard (`.zst`) dump files efficiently.

### `reddit_zst_filter.py`
This script filters streams of compressed data without loading the entire archive into RAM, making it possible to process massive datasets on standard hardware.

**Key Features:**
* **Smart Filtering**: Filter by Subreddit, Author, Date, or Regex patterns.
* **Memory Safety**: Uses chunk-based streaming to keep RAM usage low.
* **Format Flexibility**: Exports to CSV (for manual inspection) or Parquet (for high-performance reading in Pandas).

### Usage Guide

**1. Installation**
```bash
# Clone the repo
git clone [https://github.com/MartynenkoMykhailo/CSS_9_Reddit_analysis.git](https://github.com/MartynenkoMykhailo/CSS_9_Reddit_analysis.git)
cd CSS_9_Reddit_analysis

# Setup environment
python3 -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt


---


## 📊 Exploratory Data Analysis (EDA)

The heart of this project is the `eda.ipynb` notebook. It documents the journey from raw data to social insights.

### Analytical Scope
The notebook performs a multi-layered analysis of the filtered Reddit dataset:

* **Data Ingestion & Cleaning**:
    * Loading processed chunks (CSV/Parquet) from the extraction pipeline.
    * Handling missing data, type casting (timestamps, numeric metrics), and filtering outliers.
    * Normalization of text data for NLP tasks.
* **Temporal Dynamics**:
    * Analysis of posting frequency over time (hourly, daily, monthly trends).
    * Correlating activity spikes with real-world events.
* **Engagement Metrics**:
    * Distribution analysis of **Scores (Upvotes)** and **Comment counts**.
    * Identification of "Power Users" vs. casual contributors.
    * Gini coefficient analysis for engagement inequality.
* **Content Analysis**:
    * Text statistics (post length, word count distributions).
    * Keyword extraction and frequency analysis (N-grams).
    * *Subreddit-specific nuances:* Examining how distinct communities differ in their communication styles.

### Visualizations
The analysis includes various visualizations generated using `matplotlib` and `seaborn`:
* Time-series plots for activity monitoring.
* Histograms and Box-plots for score distributions (log-scale).
* Correlation heatmaps between different metadata fields.

> **How to view**: Launch Jupyter Lab (`jupyter lab`) and open `eda.ipynb` to interact with the plots and reproduce the findings.
