"""
StatisticalAnalyzer Module
Provides statistical summaries and correlation analysis.
"""

import pandas as pd
import numpy as np


class StatisticalAnalyzer:
    """Performs statistical analysis on the student performance data."""

    def __init__(self, dataframe):
        """
        Initialize the StatisticalAnalyzer.

        Args:
            dataframe (pd.DataFrame): The preprocessed dataset.
        """
        self._df = dataframe.copy()

    @property
    def dataframe(self):
        """Return a copy of the DataFrame."""
        return self._df.copy()

    def get_basic_statistics(self):
        """Return basic descriptive statistics for numeric columns."""
        return self._df.describe().round(2)

    def get_correlation_matrix(self):
        """Return correlation matrix of numeric columns."""
        numeric_cols = self._df.select_dtypes(include=[np.number])
        return numeric_cols.corr().round(3)

    def get_group_statistics(self, group_col):
        """
        Get mean scores grouped by a categorical column.

        Args:
            group_col (str): Column to group by.

        Returns:
            pd.DataFrame: Group-level statistics.
        """
        score_cols = ['math score', 'reading score', 'writing score']
        available = [c for c in score_cols if c in self._df.columns]

        if group_col not in self._df.columns:
            raise ValueError(f"Column '{group_col}' not found.")

        return self._df.groupby(group_col)[available].agg(
            ['mean', 'median', 'std', 'min', 'max']
        ).round(2)

    def get_pass_fail_summary(self):
        """Return pass/fail counts and percentages."""
        if 'pass/fail' not in self._df.columns:
            return "pass/fail column not found. Run preprocessing first."

        counts = self._df['pass/fail'].value_counts()
        percentages = (counts / len(self._df) * 100).round(1)

        summary = pd.DataFrame({
            'Count': counts,
            'Percentage': percentages
        })
        return summary

    def get_grade_summary(self):
        """Return performance grade distribution."""
        if 'performance grade' not in self._df.columns:
            return "performance grade column not found. Run preprocessing first."

        counts = self._df['performance grade'].value_counts().sort_index()
        percentages = (counts / len(self._df) * 100).round(1)

        summary = pd.DataFrame({
            'Count': counts,
            'Percentage': percentages
        })
        return summary

    def get_top_students(self, n=10, by='average score'):
        """
        Return the top n students by a given metric.

        Args:
            n (int): Number of top students.
            by (str): Column to rank by.

        Returns:
            pd.DataFrame: Top n students.
        """
        if by not in self._df.columns:
            by = 'math score'
        return self._df.nlargest(n, by)

    def get_full_summary_text(self):
        """Return a comprehensive text summary of the dataset."""
        lines = ["=" * 60]
        lines.append("STATISTICAL ANALYSIS SUMMARY")
        lines.append("=" * 60)

        stats = self.get_basic_statistics()
        lines.append("\n--- Descriptive Statistics ---")
        lines.append(stats.to_string())

        lines.append("\n--- Correlation Matrix ---")
        corr = self.get_correlation_matrix()
        lines.append(corr.to_string())

        for group in ['gender', 'lunch', 'test preparation course']:
            if group in self._df.columns:
                lines.append(f"\n--- Average Scores by {group.title()} ---")
                score_cols = ['math score', 'reading score', 'writing score']
                available = [c for c in score_cols if c in self._df.columns]
                means = self._df.groupby(group)[available].mean().round(2)
                lines.append(means.to_string())

        if 'performance grade' in self._df.columns:
            lines.append("\n--- Grade Distribution ---")
            grade_summary = self.get_grade_summary()
            lines.append(grade_summary.to_string())

        if 'pass/fail' in self._df.columns:
            lines.append("\n--- Pass/Fail Summary ---")
            pf_summary = self.get_pass_fail_summary()
            lines.append(pf_summary.to_string())

        lines.append("\n" + "=" * 60)
        return "\n".join(lines)
