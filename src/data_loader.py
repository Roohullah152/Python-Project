"""
DataLoader Module
Handles loading and basic inspection of the Student Performance dataset.
"""

import pandas as pd
import os


class DataLoader:
    """Loads CSV datasets and provides basic dataset information."""

    def __init__(self, file_path=None):
        """
        Initialize the DataLoader.

        Args:
            file_path (str, optional): Path to CSV file to load.
        """
        self._file_path = file_path
        self._dataframe = None
        self._is_loaded = False

        if file_path is not None:
            self.load(file_path)

    @property
    def file_path(self):
        """Return the path of the loaded file."""
        return self._file_path

    @property
    def dataframe(self):
        """Return a copy of the loaded DataFrame."""
        if self._dataframe is not None:
            return self._dataframe.copy()
        return None

    @property
    def is_loaded(self):
        """Check if data has been loaded successfully."""
        return self._is_loaded

    def load(self, file_path):
        """
        Load a CSV dataset from the given file path.

        Args:
            file_path (str): Path to CSV file.

        Returns:
            pd.DataFrame: The loaded DataFrame.

        Raises:
            FileNotFoundError: If file does not exist.
            ValueError: If file is not a CSV.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        if not file_path.lower().endswith('.csv'):
            raise ValueError("Only CSV files are supported.")

        self._file_path = file_path
        self._dataframe = pd.read_csv(file_path)
        self._is_loaded = True
        return self._dataframe.copy()

    def get_shape(self):
        """Return (rows, columns) of the dataset."""
        self._check_loaded()
        return self._dataframe.shape

    def get_columns(self):
        """Return list of column names."""
        self._check_loaded()
        return list(self._dataframe.columns)

    def get_dtypes(self):
        """Return data types of each column."""
        self._check_loaded()
        return self._dataframe.dtypes

    def get_info_summary(self):
        """Return a summary string of the dataset."""
        self._check_loaded()
        rows, cols = self.get_shape()
        missing = self._dataframe.isnull().sum().sum()
        duplicates = self._dataframe.duplicated().sum()

        summary = (
            f"Dataset: {os.path.basename(self._file_path)}\n"
            f"Rows: {rows}\n"
            f"Columns: {cols}\n"
            f"Total Missing Values: {missing}\n"
            f"Duplicate Rows: {duplicates}\n"
            f"\nColumn Types:\n"
        )
        for col in self._dataframe.columns:
            dtype = self._dataframe[col].dtype
            nulls = self._dataframe[col].isnull().sum()
            summary += f"  - {col}: {dtype} (missing: {nulls})\n"

        return summary

    def get_head(self, n=10):
        """Return the first n rows."""
        self._check_loaded()
        return self._dataframe.head(n)

    def get_descriptive_stats(self):
        """Return descriptive statistics for numeric columns."""
        self._check_loaded()
        return self._dataframe.describe()

    def _check_loaded(self):
        """Raise an error if no data is loaded."""
        if not self._is_loaded:
            raise RuntimeError("No dataset loaded. Call load() first.")
