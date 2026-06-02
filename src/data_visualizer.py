"""
DataVisualizer Module
Creates various visualizations for the Student Performance dataset
using Matplotlib and Seaborn.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os


class DataVisualizer:
    """Generates charts and plots for student performance data."""

    def __init__(self, dataframe, output_dir=None):
        """
        Initialize the DataVisualizer.

        Args:
            dataframe (pd.DataFrame): The preprocessed dataset.
            output_dir (str, optional): Directory to save plots.
        """
        self._df = dataframe.copy()
        self._output_dir = output_dir or os.path.join(os.getcwd(), 'plots')
        os.makedirs(self._output_dir, exist_ok=True)

        sns.set_theme(style='whitegrid', palette='Set2')
        plt.rcParams.update({'figure.figsize': (10, 6), 'font.size': 12})

    @property
    def output_dir(self):
        """Return the output directory path."""
        return self._output_dir

    def _save_and_show(self, fig, filename):
        """Save figure to file and return the figure."""
        path = os.path.join(self._output_dir, filename)
        fig.savefig(path, dpi=150, bbox_inches='tight')
        return fig

    def bar_chart_avg_scores_by_gender(self):
        """Bar chart: Average scores by gender."""
        fig, ax = plt.subplots(figsize=(10, 6))
        score_cols = ['math score', 'reading score', 'writing score']
        gender_means = self._df.groupby('gender')[score_cols].mean()

        x = np.arange(len(score_cols))
        width = 0.35
        bars1 = ax.bar(x - width/2, gender_means.loc['female'], width,
                        label='Female', color='#FF6B8A')
        bars2 = ax.bar(x + width/2, gender_means.loc['male'], width,
                        label='Male', color='#4DABF7')

        ax.set_xlabel('Subject')
        ax.set_ylabel('Average Score')
        ax.set_title('Average Scores by Gender')
        ax.set_xticks(x)
        ax.set_xticklabels(['Math', 'Reading', 'Writing'])
        ax.legend()
        ax.set_ylim(0, 100)

        for bar in bars1:
            ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                    f'{bar.get_height():.1f}', ha='center', fontsize=10)
        for bar in bars2:
            ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                    f'{bar.get_height():.1f}', ha='center', fontsize=10)

        return self._save_and_show(fig, 'bar_avg_scores_by_gender.png')

    def histogram_score_distribution(self):
        """Histogram: Distribution of all three scores."""
        fig, axes = plt.subplots(1, 3, figsize=(16, 5))
        score_cols = ['math score', 'reading score', 'writing score']
        colors = ['#FF6B8A', '#4DABF7', '#51CF66']
        titles = ['Math Score', 'Reading Score', 'Writing Score']

        for ax, col, color, title in zip(axes, score_cols, colors, titles):
            ax.hist(self._df[col].dropna(), bins=20, color=color,
                    edgecolor='white', alpha=0.8)
            ax.set_title(f'{title} Distribution')
            ax.set_xlabel('Score')
            ax.set_ylabel('Frequency')
            mean_val = self._df[col].mean()
            ax.axvline(mean_val, color='red', linestyle='--',
                       label=f'Mean: {mean_val:.1f}')
            ax.legend()

        fig.suptitle('Score Distributions', fontsize=14, y=1.02)
        fig.tight_layout()
        return self._save_and_show(fig, 'histogram_score_distribution.png')

    def pie_chart_education_levels(self):
        """Pie chart: Distribution of parental education levels."""
        fig, ax = plt.subplots(figsize=(10, 8))
        edu_counts = self._df['parental level of education'].value_counts()

        colors = ['#FF6B8A', '#4DABF7', '#51CF66', '#FFD43B', '#C084FC', '#FF922B']
        wedges, texts, autotexts = ax.pie(
            edu_counts.values, labels=edu_counts.index, autopct='%1.1f%%',
            colors=colors[:len(edu_counts)], startangle=90,
            textprops={'fontsize': 10}
        )
        ax.set_title('Parental Level of Education Distribution')
        return self._save_and_show(fig, 'pie_education_levels.png')

    def scatter_plot_math_vs_reading(self):
        """Scatter plot: Math score vs Reading score colored by gender."""
        fig, ax = plt.subplots(figsize=(10, 7))
        colors = {'female': '#FF6B8A', 'male': '#4DABF7'}

        for gender in self._df['gender'].unique():
            subset = self._df[self._df['gender'] == gender]
            ax.scatter(subset['math score'], subset['reading score'],
                      alpha=0.5, label=gender.capitalize(),
                      color=colors.get(gender, '#888'), s=30)

        ax.set_xlabel('Math Score')
        ax.set_ylabel('Reading Score')
        ax.set_title('Math Score vs Reading Score by Gender')
        ax.legend()

        from numpy.polynomial.polynomial import polyfit
        valid = self._df[['math score', 'reading score']].dropna()
        b, m = polyfit(valid['math score'], valid['reading score'], 1)
        x_line = np.linspace(valid['math score'].min(), valid['math score'].max(), 100)
        ax.plot(x_line, b + m * x_line, 'r--', alpha=0.5, label='Trend line')
        ax.legend()

        return self._save_and_show(fig, 'scatter_math_vs_reading.png')

    def line_chart_avg_scores_by_education(self):
        """Line chart: Average scores across parental education levels."""
        fig, ax = plt.subplots(figsize=(12, 6))
        score_cols = ['math score', 'reading score', 'writing score']

        edu_order = [
            "some high school", "high school", "some college",
            "associate's degree", "bachelor's degree", "master's degree"
        ]
        existing_edu = [e for e in edu_order
                        if e in self._df['parental level of education'].values]

        edu_means = self._df.groupby('parental level of education')[score_cols].mean()
        edu_means = edu_means.reindex(existing_edu)

        markers = ['o', 's', '^']
        colors = ['#FF6B8A', '#4DABF7', '#51CF66']
        labels = ['Math', 'Reading', 'Writing']

        for col, marker, color, label in zip(score_cols, markers, colors, labels):
            ax.plot(edu_means.index, edu_means[col], marker=marker,
                    color=color, linewidth=2, markersize=8, label=label)

        ax.set_xlabel('Parental Education Level')
        ax.set_ylabel('Average Score')
        ax.set_title('Average Scores by Parental Education Level')
        ax.legend()
        plt.xticks(rotation=20, ha='right')
        fig.tight_layout()
        return self._save_and_show(fig, 'line_avg_by_education.png')

    def boxplot_scores_by_lunch(self):
        """Box plot: Score comparison by lunch type."""
        fig, axes = plt.subplots(1, 3, figsize=(16, 5))
        score_cols = ['math score', 'reading score', 'writing score']
        titles = ['Math Score', 'Reading Score', 'Writing Score']

        for ax, col, title in zip(axes, score_cols, titles):
            self._df.boxplot(column=col, by='lunch', ax=ax)
            ax.set_title(title)
            ax.set_xlabel('Lunch Type')
            ax.set_ylabel('Score')

        fig.suptitle('Scores by Lunch Type', fontsize=14, y=1.02)
        fig.tight_layout()
        return self._save_and_show(fig, 'boxplot_scores_by_lunch.png')

    def heatmap_correlation(self):
        """Heatmap: Correlation matrix for numeric columns."""
        fig, ax = plt.subplots(figsize=(10, 8))
        numeric_cols = self._df.select_dtypes(include=[np.number]).columns
        corr_matrix = self._df[numeric_cols].corr()

        sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0,
                    fmt='.2f', linewidths=0.5, ax=ax, vmin=-1, vmax=1)
        ax.set_title('Correlation Heatmap of Numeric Features')
        fig.tight_layout()
        return self._save_and_show(fig, 'heatmap_correlation.png')

    def bar_chart_test_prep_impact(self):
        """Bar chart: Impact of test preparation course on scores."""
        fig, ax = plt.subplots(figsize=(10, 6))
        score_cols = ['math score', 'reading score', 'writing score']
        prep_means = self._df.groupby('test preparation course')[score_cols].mean()

        x = np.arange(len(score_cols))
        width = 0.35
        bars1 = ax.bar(x - width/2, prep_means.loc['completed'], width,
                        label='Completed', color='#51CF66')
        bars2 = ax.bar(x + width/2, prep_means.loc['none'], width,
                        label='None', color='#FF922B')

        ax.set_xlabel('Subject')
        ax.set_ylabel('Average Score')
        ax.set_title('Impact of Test Preparation Course on Scores')
        ax.set_xticks(x)
        ax.set_xticklabels(['Math', 'Reading', 'Writing'])
        ax.legend()
        ax.set_ylim(0, 100)

        for bar in bars1:
            ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                    f'{bar.get_height():.1f}', ha='center', fontsize=10)
        for bar in bars2:
            ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                    f'{bar.get_height():.1f}', ha='center', fontsize=10)

        return self._save_and_show(fig, 'bar_test_prep_impact.png')

    def bar_chart_grade_distribution(self):
        """Bar chart: Distribution of performance grades."""
        fig, ax = plt.subplots(figsize=(8, 6))

        if 'performance grade' not in self._df.columns:
            return None

        grade_order = ['A', 'B', 'C', 'D', 'F']
        grade_counts = self._df['performance grade'].value_counts().reindex(
            grade_order, fill_value=0
        )
        colors = ['#51CF66', '#4DABF7', '#FFD43B', '#FF922B', '#FF6B8A']
        ax.bar(grade_counts.index, grade_counts.values, color=colors)
        ax.set_xlabel('Grade')
        ax.set_ylabel('Number of Students')
        ax.set_title('Performance Grade Distribution')

        for i, v in enumerate(grade_counts.values):
            ax.text(i, v + 2, str(v), ha='center', fontsize=12, fontweight='bold')

        return self._save_and_show(fig, 'bar_grade_distribution.png')

    def scatter_total_vs_ethnicity(self):
        """Scatter/Strip plot: Total scores by race/ethnicity."""
        fig, ax = plt.subplots(figsize=(12, 6))

        if 'total score' not in self._df.columns:
            return None

        sns.stripplot(data=self._df, x='race/ethnicity', y='total score',
                      hue='gender', dodge=True, alpha=0.4, ax=ax, size=4)
        ax.set_title('Total Scores by Race/Ethnicity and Gender')
        ax.set_xlabel('Race/Ethnicity')
        ax.set_ylabel('Total Score')
        return self._save_and_show(fig, 'scatter_total_by_ethnicity.png')

    def generate_all_visualizations(self):
        """Generate all visualizations and return list of file paths."""
        viz_methods = [
            self.bar_chart_avg_scores_by_gender,
            self.histogram_score_distribution,
            self.pie_chart_education_levels,
            self.scatter_plot_math_vs_reading,
            self.line_chart_avg_scores_by_education,
            self.boxplot_scores_by_lunch,
            self.heatmap_correlation,
            self.bar_chart_test_prep_impact,
            self.bar_chart_grade_distribution,
            self.scatter_total_vs_ethnicity,
        ]

        generated = []
        for method in viz_methods:
            try:
                fig = method()
                if fig is not None:
                    plt.close(fig)
                    generated.append(method.__name__)
            except Exception as e:
                print(f"Warning: {method.__name__} failed: {e}")

        return generated
