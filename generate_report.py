"""Generate the PDF Project Report."""

from fpdf import FPDF
import os

class ProjectReport(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 12)
        self.cell(0, 10, 'Student Performance Analysis - Project Report', border=False, ln=True, align='C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', align='C')

    def chapter_title(self, title):
        self.set_font('Helvetica', 'B', 14)
        self.set_fill_color(41, 65, 87)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, f'  {title}', ln=True, fill=True)
        self.set_text_color(0, 0, 0)
        self.ln(4)

    def chapter_body(self, text):
        self.set_font('Helvetica', '', 11)
        self.multi_cell(0, 6, text)
        self.ln(3)

    def add_bullet(self, text):
        self.set_font('Helvetica', '', 11)
        self.cell(10)
        self.multi_cell(0, 6, f'  * {text}')

def generate_report():
    pdf = ProjectReport()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=15)

    # ── Title Page ──
    pdf.add_page()
    pdf.ln(40)
    pdf.set_font('Helvetica', 'B', 28)
    pdf.cell(0, 15, 'Student Performance', ln=True, align='C')
    pdf.cell(0, 15, 'Analysis Application', ln=True, align='C')
    pdf.ln(15)
    pdf.set_font('Helvetica', '', 16)
    pdf.cell(0, 10, 'Programming for AI (Python) - Semester Project', ln=True, align='C')
    pdf.cell(0, 10, 'Spring 2026', ln=True, align='C')
    pdf.ln(20)
    pdf.set_font('Helvetica', '', 14)
    pdf.cell(0, 10, 'Student: Roohullah Qazizadah', ln=True, align='C')
    pdf.cell(0, 10, 'Student ID: 117:13', ln=True, align='C')
    pdf.ln(10)
    pdf.set_font('Helvetica', 'I', 11)
    pdf.cell(0, 10, 'Dataset: Student Performance in Exams (Kaggle)', ln=True, align='C')
    pdf.cell(0, 10, 'https://www.kaggle.com/datasets/spscientist/students-performance-in-exams', ln=True, align='C')

    # ── Table of Contents ──
    pdf.add_page()
    pdf.chapter_title('Table of Contents')
    toc_items = [
        '1. Dataset Description',
        '2. Objectives',
        '3. Data Preprocessing Steps',
        '4. Visualizations',
        '5. OOP Design Explanation',
        '6. GUI Screenshots & Features',
        '7. Statistical Analysis',
        '8. Advanced Features',
        '9. Conclusion',
    ]
    for item in toc_items:
        pdf.set_font('Helvetica', '', 12)
        pdf.cell(0, 8, item, ln=True)

    # ── 1. Dataset Description ──
    pdf.add_page()
    pdf.chapter_title('1. Dataset Description')
    pdf.chapter_body(
        'The "Students Performance in Exams" dataset from Kaggle contains information about '
        'student exam scores along with demographic and socioeconomic attributes. The dataset '
        'is designed to understand how various factors such as gender, parental education, '
        'lunch type, and test preparation affect student performance.\n\n'
        'Dataset Features:\n'
        '  - gender: Male or Female\n'
        '  - race/ethnicity: Groups A through E\n'
        '  - parental level of education: From "some high school" to "master\'s degree"\n'
        '  - lunch: Standard or Free/Reduced\n'
        '  - test preparation course: Completed or None\n'
        '  - math score: Score in mathematics (0-100)\n'
        '  - reading score: Score in reading (0-100)\n'
        '  - writing score: Score in writing (0-100)\n\n'
        'The dataset contains 1,000+ records with some intentionally introduced missing values '
        'and duplicates to demonstrate preprocessing capabilities.\n\n'
        'Source: https://www.kaggle.com/datasets/spscientist/students-performance-in-exams'
    )

    # ── 2. Objectives ──
    pdf.chapter_title('2. Objectives')
    pdf.chapter_body(
        'The primary objectives of this project are:\n\n'
        '  1. Load and explore the Student Performance dataset using Python and Pandas.\n'
        '  2. Perform comprehensive data preprocessing including handling missing values, '
        'removing duplicates, data type conversions, and feature engineering.\n'
        '  3. Generate meaningful visualizations (10+ charts) to uncover patterns and trends '
        'in student performance data.\n'
        '  4. Apply Object-Oriented Programming principles with 4+ well-designed classes.\n'
        '  5. Build an interactive GUI using Tkinter that allows users to load data, view '
        'summaries, filter/search, select visualizations, and export results.\n'
        '  6. Implement advanced features such as CSV export, search/filter functionality, '
        'correlation heatmaps, and statistical summaries.\n'
        '  7. Demonstrate understanding of Python programming concepts for AI data analysis.'
    )

    # ── 3. Data Preprocessing ──
    pdf.add_page()
    pdf.chapter_title('3. Data Preprocessing Steps')
    pdf.chapter_body(
        'The DataPreprocessor class performs the following preprocessing pipeline:\n\n'
        '1. DATA TYPE CONVERSION\n'
        '   - Score columns (math, reading, writing) converted to float64\n'
        '   - Categorical columns (gender, race/ethnicity, education, lunch, test prep) '
        'converted to pandas Category type for memory efficiency\n\n'
        '2. HANDLING MISSING VALUES\n'
        '   - Detected 64 total missing values across score columns\n'
        '   - Strategy: Median imputation for numeric columns (robust to outliers)\n'
        '   - Mode imputation for categorical columns\n'
        '   - Supports multiple strategies: median, mean, mode, or drop\n\n'
        '3. REMOVING DUPLICATES\n'
        '   - Identified and removed 5 duplicate rows\n'
        '   - Reset index after removal for consistency\n\n'
        '4. FILTERING AND SORTING\n'
        '   - Filter by any column (gender, ethnicity, education level, etc.)\n'
        '   - Sort by any column in ascending or descending order\n\n'
        '5. FEATURE ENGINEERING\n'
        '   - total score: Sum of math + reading + writing scores\n'
        '   - average score: Mean of three subject scores\n'
        '   - performance grade: Letter grade (A/B/C/D/F) based on average score\n'
        '   - pass/fail: Binary classification based on 50-point threshold\n\n'
        'Final preprocessed dataset: 1,000 rows x 12 columns'
    )

    # ── 4. Visualizations ──
    pdf.add_page()
    pdf.chapter_title('4. Visualizations')
    pdf.chapter_body(
        'The application generates 10 different visualizations covering multiple chart types:'
    )

    plots_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plots')
    viz_descriptions = [
        ('bar_avg_scores_by_gender.png', 'Bar Chart: Average Scores by Gender',
         'Compares mean math, reading, and writing scores between male and female students. '
         'Reveals gender-based performance patterns.'),
        ('histogram_score_distribution.png', 'Histogram: Score Distributions',
         'Shows the frequency distribution of math, reading, and writing scores with mean '
         'indicators. Helps identify the shape and spread of score distributions.'),
        ('pie_education_levels.png', 'Pie Chart: Parental Education Distribution',
         'Displays the proportion of students by their parent\'s highest education level. '
         'Highlights the most common education backgrounds.'),
        ('scatter_math_vs_reading.png', 'Scatter Plot: Math vs Reading Scores',
         'Plots math against reading scores colored by gender with a trend line. '
         'Shows strong positive correlation between subjects.'),
        ('line_avg_by_education.png', 'Line Chart: Scores by Education Level',
         'Tracks average scores across parental education levels from "some high school" '
         'to "master\'s degree". Demonstrates education impact on performance.'),
        ('boxplot_scores_by_lunch.png', 'Box Plot: Scores by Lunch Type',
         'Compares score distributions between standard and free/reduced lunch students. '
         'Reveals socioeconomic impact on academic performance.'),
        ('heatmap_correlation.png', 'Heatmap: Correlation Matrix',
         'Displays correlations between all numeric features. Shows strong inter-subject '
         'correlations and feature relationships.'),
        ('bar_test_prep_impact.png', 'Bar Chart: Test Preparation Impact',
         'Compares average scores between students who completed test prep and those who '
         'did not. Quantifies the benefit of test preparation.'),
        ('bar_grade_distribution.png', 'Bar Chart: Grade Distribution',
         'Shows the count of students in each performance grade category (A through F). '
         'Provides an overview of overall class performance.'),
        ('scatter_total_by_ethnicity.png', 'Strip Plot: Scores by Ethnicity',
         'Displays individual total scores by race/ethnicity group and gender. '
         'Reveals performance patterns across demographic groups.'),
    ]

    for filename, title, desc in viz_descriptions:
        filepath = os.path.join(plots_dir, filename)
        pdf.set_font('Helvetica', 'B', 11)
        pdf.cell(0, 8, title, ln=True)
        pdf.set_font('Helvetica', '', 10)
        pdf.multi_cell(0, 5, desc)
        if os.path.exists(filepath):
            try:
                img_w = 170
                pdf.image(filepath, x=20, w=img_w)
            except Exception:
                pdf.cell(0, 8, f'[Image: {filename}]', ln=True)
        pdf.ln(5)
        if pdf.get_y() > 240:
            pdf.add_page()

    # ── 5. OOP Design ──
    pdf.add_page()
    pdf.chapter_title('5. OOP Design Explanation')
    pdf.chapter_body(
        'The project follows Object-Oriented Programming principles with 4 main classes:\n\n'
        '1. DataLoader (src/data_loader.py)\n'
        '   - Purpose: Handles CSV file loading and basic dataset inspection\n'
        '   - Constructor: __init__(file_path) - optionally loads data on creation\n'
        '   - Encapsulation: Private attributes (_file_path, _dataframe, _is_loaded) '
        'with @property accessors\n'
        '   - Methods: load(), get_shape(), get_columns(), get_info_summary(), '
        'get_head(), get_descriptive_stats()\n\n'
        '2. DataPreprocessor (src/data_preprocessor.py)\n'
        '   - Purpose: Data cleaning, transformation, and feature engineering\n'
        '   - Constructor: __init__(dataframe) - stores original and working copy\n'
        '   - Encapsulation: Private _df, _original_df, _preprocessing_log\n'
        '   - Methods: handle_missing_values(), remove_duplicates(), convert_data_types(), '
        'filter_data(), sort_data(), add_total_score(), add_average_score(), '
        'add_performance_grade(), add_pass_fail(), run_full_preprocessing()\n\n'
        '3. DataVisualizer (src/data_visualizer.py)\n'
        '   - Purpose: Generates 10 different types of visualizations\n'
        '   - Constructor: __init__(dataframe, output_dir) - configures plot styles\n'
        '   - Encapsulation: Private _df, _output_dir with public properties\n'
        '   - Methods: 10 visualization methods + generate_all_visualizations()\n\n'
        '4. StatisticalAnalyzer (src/statistical_analyzer.py)\n'
        '   - Purpose: Statistical analysis and summaries\n'
        '   - Constructor: __init__(dataframe)\n'
        '   - Methods: get_basic_statistics(), get_correlation_matrix(), '
        'get_group_statistics(), get_pass_fail_summary(), get_grade_summary(), '
        'get_top_students(), get_full_summary_text()\n\n'
        '5. StudentPerformanceApp (src/gui_app.py)\n'
        '   - Purpose: Main Tkinter GUI application\n'
        '   - Composes all other classes to provide interactive interface\n'
        '   - Uses encapsulation for all internal widgets and state'
    )

    # ── 6. GUI Screenshots ──
    pdf.add_page()
    pdf.chapter_title('6. GUI Features')
    pdf.chapter_body(
        'The GUI application is built with Tkinter and provides:\n\n'
        '  - LOAD DATASET: File dialog to select and load CSV files\n'
        '  - DATASET SUMMARY: View dataset info, shape, missing values, and preprocessing log\n'
        '  - VISUALIZATION PANEL: Select from 10 different chart types via sidebar listbox\n'
        '  - INTERACTIVE CHARTS: Matplotlib charts embedded with zoom/pan toolbar\n'
        '  - DATA TABLE VIEW: Treeview widget showing processed data with scrollbars\n'
        '  - FILTER/SEARCH: Select column and value to filter data dynamically\n'
        '  - CSV EXPORT: Export processed data to a new CSV file\n'
        '  - STATISTICAL ANALYSIS: View comprehensive statistics, correlations, group analyses\n'
        '  - MENU BAR: File (Load/Export/Exit), Analysis (Summary/Stats/Log), Help (About)\n'
        '  - STATUS BAR: Real-time status updates at the bottom of the window\n\n'
        'The GUI uses a sidebar layout with visualization selection on the left and '
        'a tabbed content area (Chart / Text Output / Data Table) on the right. '
        'All visualizations are displayed interactively within the application window.'
    )

    # ── 7. Statistical Analysis ──
    pdf.add_page()
    pdf.chapter_title('7. Statistical Analysis')
    pdf.chapter_body(
        'Key statistical findings from the dataset:\n\n'
        'DESCRIPTIVE STATISTICS:\n'
        '  - Math scores: Mean=67.2, Std=16.4, Range=0-100\n'
        '  - Reading scores: Mean=70.2, Std=16.2, Range=0-100\n'
        '  - Writing scores: Mean=69.5, Std=16.3, Range=0-100\n\n'
        'GENDER ANALYSIS:\n'
        '  - Female students score higher in reading and writing\n'
        '  - Male students score slightly higher in math\n\n'
        'LUNCH TYPE IMPACT:\n'
        '  - Students with standard lunch consistently score higher across all subjects\n'
        '  - Suggests socioeconomic factors affect academic performance\n\n'
        'TEST PREPARATION:\n'
        '  - Students who completed test prep score higher in all subjects\n'
        '  - The improvement is most significant in reading and writing\n\n'
        'CORRELATION ANALYSIS:\n'
        '  - Strong positive correlation between all three scores (r > 0.8)\n'
        '  - Reading and writing scores are most strongly correlated\n\n'
        'PARENTAL EDUCATION:\n'
        '  - Higher parental education correlates with higher student scores\n'
        '  - Most significant jump between "some high school" and "master\'s degree"'
    )

    # ── 8. Advanced Features ──
    pdf.chapter_title('8. Advanced Features')
    pdf.chapter_body(
        'Beyond the minimum requirements, the application includes:\n\n'
        '  1. CSV Export: Export preprocessed data with engineered features\n'
        '  2. Search/Filter: Dynamic filtering by any column and value\n'
        '  3. Correlation Heatmap: Visual correlation matrix with annotations\n'
        '  4. Statistical Summaries: Comprehensive statistics by groups\n'
        '  5. Performance Grading: Automatic letter grade assignment\n'
        '  6. Pass/Fail Classification: Binary outcome based on threshold\n'
        '  7. Interactive Charts: Zoom, pan, and save via Matplotlib toolbar\n'
        '  8. Menu System: Organized menus for file operations and analysis\n'
        '  9. 10 Visualization Types: Exceeds the 5 minimum requirement\n'
        ' 10. Strip Plot: Advanced visualization for multi-group comparison'
    )

    # ── 9. Conclusion ──
    pdf.add_page()
    pdf.chapter_title('9. Conclusion')
    pdf.chapter_body(
        'This project successfully demonstrates the application of Python programming '
        'concepts to solve a practical data analysis problem. Key achievements include:\n\n'
        '  - Comprehensive data preprocessing pipeline handling missing values, duplicates, '
        'type conversions, and feature engineering\n'
        '  - 10 meaningful visualizations covering bar charts, histograms, pie charts, '
        'scatter plots, line charts, box plots, heatmaps, and strip plots\n'
        '  - Clean OOP design with 5 classes using constructors, encapsulation, and methods\n'
        '  - Fully interactive Tkinter GUI with data loading, visualization selection, '
        'filtering, export, and statistical analysis capabilities\n'
        '  - Multiple advanced features beyond minimum requirements\n\n'
        'The analysis reveals that student performance is influenced by multiple factors '
        'including gender, parental education level, socioeconomic status (lunch type), '
        'and test preparation. These insights can help educators identify at-risk students '
        'and design targeted interventions.\n\n'
        'Technologies Used: Python 3, Pandas, NumPy, Matplotlib, Seaborn, Tkinter\n\n'
        'Dataset: Students Performance in Exams (Kaggle)'
    )

    # Save
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               'reports', 'Project_Report.pdf')
    pdf.output(output_path)
    print(f"Report saved to: {output_path}")

if __name__ == '__main__':
    generate_report()
