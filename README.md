# AI-Powered Institution Discovery & Analytics Platform

An end-to-end machine learning web application developed during my **AI Developer Internship** at **KGE Technologies Pvt. Ltd.** (May–June 2026). The platform processes **12,585+ educational institution records** to deliver interactive analytics, unsupervised segmentation, on-demand recommendations, smart search, and automated PDF reporting.

## Key Features
- **Interactive Analytics Dashboard:** Visualizes institutional distribution across states, ownership types (8,520 Private, 3,948 Government, 117 Deemed), and categories (3,065 Engineering, 9,520 Arts & Science).
- **Institution Segmentation (K-Means):** Cleans categorical whitespace, applies Label Encoding and Z-score Feature Scaling (`StandardScaler`), and segments institutions into **5 clusters** using Euclidean distance.
- **Memory-Efficient Recommendation Engine:** Builds combined text profiles using **TF-IDF Vectorization** and computes **Cosine Similarity on demand** rather than precomputing a full similarity matrix, keeping memory usage low.
- **Smart Search Module:** Heuristic query parser that handles spacing variations in natural language queries (e.g., `"private engineering colleges in tamilnadu"`).
- **Automated PDF Report Generation:** Exports print-ready reports using **ReportLab** `Table` objects with dynamic text wrapping, plus a runtime monkeypatch (`reportlab_patch.py`) to resolve Python 3.8 OpenSSL `md5(usedforsecurity=...)` compatibility crashes.

## Tech Stack
- **Frontend / Web App:** Streamlit
- **Machine Learning & Data:** Python, Pandas, Scikit-learn (K-Means, TF-IDF, Cosine Similarity, StandardScaler)
- **Reporting:** ReportLab

## Repository Structure
```text
institution-discovery-platform/
├── reportlab_patch.py   # Python 3.8 OpenSSL MD5 compatibility patch for ReportLab
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## Quickstart
```bash
git clone [https://github.com/praphulc/institution-discovery-platform.git](https://github.com/praphulc/institution-discovery-platform.git)
cd institution-discovery-platform
pip install -r requirements.txt
streamlit run app.py
```
