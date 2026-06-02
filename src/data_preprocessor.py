"""
DataPreprocessor Module
Handles data cleaning, transformations, and feature engineering
for the Student Performance dataset.
"""

import pandas as pd
import numpy as np


class DataPreprocessor:
    """Cleans, transforms, and engineers features in the dataset."""

    def __init__(self, dataframe):
        """
        Initialize with a DataFrame.

        Args:
            dataframe (pd.DataFrame): Raw dataset.
        """
        self._original_df = dataframe.copy()
        self._df = dataframe.copy()
        self._preprocessing_log = []

    @property
    def dataframe(self):
        """Return the current (processed) DataFrame."""
        return self._df.copy()

    @property
    def original_dataframe(self):
        """Return the original (unprocessed) DataFrame."""
        return self._original_df.copy()

    @property
    def preprocessing_log(self):
        """Return the log of all preprocessing steps performed."""
        return list(self._preprocessing_log)

    def handle_missing_values(self, strategy='median'):
        """
        Handle missing values in the dataset.

        Args:
            strategy (str): 'median', 'mean', 'mode', or 'drop'.

        Returns:
            int: Number of missing values handled.
        """
        missing_before = self._df.isnull().sum().sum()

        if strategy == 'drop':
            self._df.dropna(inplace=True)
        else:
            for col in self._df.columns:
                if self._df[col].isnull().sum() > 0:
                    if self._df[col].dtype in ['float64', 'int64', 'float32', 'int32']:
                        if strategy == 'median':
                            fill_val = self._df[col].median()
                        elif strategy == 'mean':
                            fill_val = self._df[col].mean()
                        else:
                            fill_val = self._df[col].mode()[0]
                        self._df[col] = self._df[col].fillna(fill_val)
                    else:
                        fill_val = self._df[col].mode()[0]
                        self._df[col] = self._df[col].fillna(fill_val)

        missing_after = self._df.isnull().sum().sum()
        handled = missing_before - missing_after
        self._preprocessing_log.append(
            f"Missing values handled: {handled} (strategy: {strategy})"
        )
        return handled

    def remove_duplicates(self):
        """
        Remove duplicate rows from the dataset.

        Returns:
            int: Number of duplicates removed.
        """
        before = len(self._df)
        self._df.drop_duplicates(inplace=True)
        self._df.reset_index(drop=True, inplace=True)
        removed = before - len(self._df)
        self._preprocessing_log.append(f"Duplicates removed: {removed}")
        return removed

    def convert_data_types(self):
        """
        Convert score columns to numeric and categorical columns to category type.

        Returns:
            dict: Mapping of column name -> new dtype.
        """
        conversions = {}
        score_cols = ['math score', 'reading score', 'writing score']

        for col in score_cols:
            if col in self._df.columns:
                self._df[col] = pd.to_numeric(self._df[col], errors='coerce')
                conversions[col] = 'float64'

        categorical_cols = [
            'gender', 'race/ethnicity', 'parental level of education',
            'lunch', 'test preparation course'
        ]
        for col in categorical_cols:
            if col in self._df.columns:
                self._df[col] = self._df[col].astype('category')
                conversions[col] = 'category'

        self._preprocessing_log.append(
            f"Data types converted for {len(conversions)} columns"
        )
        return conversions

    def filter_data(self, column, value):
        """
        Filter the dataset by a specific column value.

        Args:
            column (str): Column name to filter on.
            value: Value to filter for.

        Returns:
            pd.DataFrame: Filtered DataFrame.
        """
        if column not in self._df.columns:
            raise ValueError(f"Column '{column}' not found in dataset.")
        filtered = self._df[self._df[column] == value].copy()
        return filtered

    def sort_data(self, column, ascending=True):
        """
        Sort the dataset by a given column.

        Args:
            column (str): Column name to sort by.
            ascending (bool): Sort order.

        Returns:
            pd.DataFrame: Sorted DataFrame.
        """
        if column not in self._df.columns:
            raise ValueError(f"Column '{column}' not found in dataset.")
        return self._df.sort_values(by=column, ascending=ascending).copy()

    def add_total_score(self):
        """Add a 'total score' column (math + reading + writing)."""
        score_cols = ['math score', 'reading score', 'writing score']
        if all(c in self._df.columns for c in score_cols):
            self._df['total score'] = (
                self._df['math score'] +
                self._df['reading score'] +
                self._df['writing score']
            )
            self._preprocessing_log.append("Feature added: total score")

    def add_average_score(self):
        """Add an 'average score' column."""
        score_cols = ['math score', 'reading score', 'writing score']
        if all(c in self._df.columns for c in score_cols):
            self._df['average score'] = (
                self._df[score_cols].mean(axis=1).round(2)
            )
            self._preprocessing_log.append("Feature added: average score")

    def add_performance_grade(self):
        """
        Add a 'performance grade' column based on average score.
        A: >=90, B: >=80, C: >=70, D: >=60, F: <60
        """
        if 'average score' not in self._df.columns:
            self.add_average_score()

        conditions = [
            self._df['average score'] >= 90,
            self._df['average score'] >= 80,
            self._df['average score'] >= 70,
            self._df['average score'] >= 60,
            self._df['average score'] < 60,
        ]
        grades = ['A', 'B', 'C', 'D', 'F']
        self._df['performance grade'] = np.select(conditions, grades, default='F')
        self._preprocessing_log.append("Feature added: performance grade")

    def add_pass_fail(self, threshold=50):
        """
        Add a 'pass/fail' column based on whether all scores >= threshold.

        Args:
            threshold (int): Minimum score to pass.
        """
        score_cols = ['math score', 'reading score', 'writing score']
        if all(c in self._df.columns for c in score_cols):
            self._df['pass/fail'] = self._df[score_cols].apply(
                lambda row: 'Pass' if all(row >= threshold) else 'Fail', axis=1
            )
            self._preprocessing_log.append(
                f"Feature added: pass/fail (threshold={threshold})"
            )

    def run_full_preprocessing(self, missing_strategy='median'):
        """
        Run the full preprocessing pipeline.

        Args:
            missing_strategy (str): Strategy for handling missing values.

        Returns:
            pd.DataFrame: Fully preprocessed DataFrame.
        """
        self.convert_data_types()
        self.handle_missing_values(strategy=missing_strategy)
        self.remove_duplicates()
        self.add_total_score()
        self.add_average_score()
        self.add_performance_grade()
        self.add_pass_fail()
        return self._df.copy()

    def get_preprocessing_summary(self):
        """Return a summary of all preprocessing steps performed."""
        summary = "Preprocessing Steps:\n"
        for i, step in enumerate(self._preprocessing_log, 1):
            summary += f"  {i}. {step}\n"
        summary += f"\nFinal shape: {self._df.shape[0]} rows x {self._df.shape[1]} columns"
        return summary
