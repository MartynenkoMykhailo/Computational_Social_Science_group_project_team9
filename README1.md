# CSS Team 9: Reddit Social Analysis

![Project Status](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Course](https://img.shields.io/badge/Course-CSS_2025_NaUKMA-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## 📄 Project Overview & Research Summary

This repository hosts the **Computational Social Science (CSS)** research project conducted by **Team 9** for the 2025 course at **NaUKMA**.

**Research Goal:**
The primary objective of this project is to investigate social dynamics, user engagement patterns, and discourse trends within specific Reddit communities. By leveraging high-performance data engineering tools and statistical analysis, we process terabyte-scale historical archives to analyze:
1.  **Temporal Dynamics:** How discourse evolves during specific timeframes or events.
2.  **Engagement Structure:** The distribution of influence (scores, comments) among users.
3.  **Content Patterns:** Semantic analysis of community-specific language.

The workflow is divided into two distinct stages: **Data Engineering (Extraction)** followed by **Data Analysis (EDA)**.

---

## 💾 Data Source

**Initial Dataset (HW3 Output):**
* [**🔗 Link to Processed Dataset**](#) *(Replace this with your actual link to Google Drive, S3, or the specific HW3 output file)*

**Raw Data Source:**
The pipeline is designed to work with full Reddit dumps (Pushshift archives). Raw Zstandard (`.zst`) files can be sourced from [Academic Torrents](https://academictorrents.com/details/30dee5f0406da7a353aff6a8caa2d54fd01f2ca1).

---

## ⚙️ Setup & Environment

### Prerequisites
* **Python 3.13** or higher.
* **Git** for version control.

### Installation
We recommend using a virtual environment to manage dependencies.

**1. Clone the repository:**
```bash
git clone [https://github.com/MartynenkoMykhailo/CSS_9_Reddit_analysis.git](https://github.com/MartynenkoMykhailo/CSS_9_Reddit_analysis.git)
cd CSS_9_Reddit_analysis
```

**2. Set up the virtual environment:**
```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
```

---

## 🛠 Part 1: Data Engineering (Extraction)

Before analysis can begin, data must be extracted from the compressed Reddit dumps. We developed a custom tool, `reddit_zst_filter.py`, which filters streams of compressed data without loading the entire archive into RAM.

### Features
* **Memory Safety:** Uses chunk-based streaming to process files larger than available RAM.
* **Format Flexibility:** Exports to CSV (for manual inspection) or Parquet (optimized for pandas).
* **Regex Support:** Advanced pattern matching for identifying topics or keywords.

### Usage Examples
The general syntax is: `python reddit_zst_filter.py <input_folder> [options]`

**Example 1: Filter by Subreddit (Basic)**
Extract all comments from the "Ukraine" subreddit:
```bash
python reddit_zst_filter.py ./raw_dumps --field subreddit --value "ukraine"
```

**Example 2: Filter by Topic (Regex)**
Extract comments mentioning specific keywords across all files:
```bash
python reddit_zst_filter.py ./raw_dumps --value "kyiv,zelensky" --regex
```

**Example 3: Export to Parquet (Recommended)**
Save the output as Parquet files for faster loading in the EDA notebook:
```bash
python reddit_zst_filter.py ./raw_dumps --value "politics" --format parquet --output_dir ./data_parquet
```

---

## 📊 Part 2: Exploratory Data Analysis (EDA)

Once the data is filtered and saved to the `output/` directory (or your specified folder), the `eda.ipynb` notebook performs the statistical and visual analysis.

### Analytical Scope
The notebook covers the following dimensions:
1.  **Data Ingestion & Cleaning**: Handling missing data, type casting timestamps, and filtering outliers.
2.  **Temporal Dynamics**: Visualizing posting frequency (hourly/daily) and correlating spikes with real-world events.
3.  **Engagement Metrics**: Gini coefficient analysis for engagement inequality, "Power User" identification, and score distributions.
4.  **Content Analysis**: N-gram generation and text statistics.

### How to Run the Analysis
1.  Ensure you have filtered data from Part 1.
2.  Launch Jupyter Lab or Notebook:
    ```bash
    jupyter lab
    ```
3.  Open **`eda.ipynb`**.
4.  Update the file path in the first cell to point to your filtered dataset (e.g., `df = pd.read_csv('output/your_file.csv')` or `pd.read_parquet(...)`).
5.  Run all cells to generate visualizations.

---

## 📂 Files and Folder Structure

| File / Folder | Description |
| :--- | :--- |
| `eda.ipynb` | **Analysis Core.** Jupyter Notebook containing statistics, visualizations, and findings. |
| `reddit_zst_filter.py` | **Extraction Tool.** Main script for filtering `.zst` compressed dumps. |
| `reddit_pipeline.py` | Automation script for batch processing multiple files. |
| `config.json` | Configuration file for memory chunk sizes and I/O settings. |
| `requirements.txt` | List of Python dependencies (pandas, pyarrow, zstandard, etc.). |
| `output/` | Default folder where filtered data is saved. |
| `media/` | Images and assets used in documentation. |

---

## 👥 Credits

* **Team 9**: Project implementation for CSS 2025, NaUKMA.
* **Methodology**: Filtering logic adapted from [Watchful1's](https://github.com/Watchful1) archive tools.
* **Data**: Reddit data provided via Pushshift archives.
