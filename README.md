# Student Performance Analysis

A Python-based AI data analysis application that analyzes the **Student Performance in Exams** dataset from Kaggle. Built as a semester project for the **Programming for AI (Python)** course.

## Features

- **Data Loading**: Load CSV datasets via GUI file dialog
- **Data Preprocessing**: Missing value handling, duplicate removal, type conversion, feature engineering
- **10 Visualizations**: Bar charts, histograms, pie charts, scatter plots, line charts, box plots, heatmaps, strip plots
- **OOP Design**: 5 classes with constructors, encapsulation, and methods
- **Interactive GUI**: Tkinter-based interface with chart display, data table, filtering, and export
- **Statistical Analysis**: Descriptive statistics, correlation analysis, group comparisons
- **Advanced Features**: CSV export, search/filter, correlation heatmap, performance grading

## Project Structure

```
student-performance-analysis/
├── main.py                    # Entry point - run this to launch the GUI
├── data/
│   ├── StudentsPerformance.csv   # Dataset
│   └── download_dataset.py       # Dataset generator
├── src/
│   ├── __init__.py
│   ├── data_loader.py            # DataLoader class
│   ├── data_preprocessor.py      # DataPreprocessor class
│   ├── data_visualizer.py        # DataVisualizer class
│   ├── statistical_analyzer.py   # StatisticalAnalyzer class
│   └── gui_app.py                # StudentPerformanceApp (Tkinter GUI)
├── plots/                        # Generated visualization images
├── reports/
│   ├── Project_Report.pdf        # Project report
│   └── Presentation_Slides.pptx  # Presentation slides
├── generate_report.py            # Report generator
├── generate_slides.py            # Slides generator
└── requirements.txt
```

## Requirements

- Python 3.8+
- pandas
- numpy
- matplotlib
- seaborn
- tkinter (included with Python)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

1. Click **"Load Dataset"** and select `data/StudentsPerformance.csv`
2. View the dataset summary in the Text Output tab
3. Select a visualization from the sidebar and click "Show Visualization"
4. Use Filter/Search to explore subsets of data
5. Export processed data using File > Export CSV

## Dataset

**Students Performance in Exams** - [Kaggle Link](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams)

Features: gender, race/ethnicity, parental level of education, lunch, test preparation course, math score, reading score, writing score

## OOP Classes

1. **DataLoader**: CSV loading and dataset inspection
2. **DataPreprocessor**: Data cleaning, transformation, and feature engineering
3. **DataVisualizer**: 10 visualization methods using Matplotlib/Seaborn
4. **StatisticalAnalyzer**: Statistical summaries and correlation analysis
5. **StudentPerformanceApp**: Main Tkinter GUI application

## Technologies

Python, NumPy, Pandas, Matplotlib, Seaborn, Tkinter
