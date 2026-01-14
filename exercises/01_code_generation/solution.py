"""
CSV Data Processor - Reference Implementation

This module provides a simple yet robust CSV data processor that can load,
filter, transform, and save CSV data with proper error handling.
"""

import csv
from pathlib import Path
from typing import List, Dict, Callable, Optional, Any


class CSVProcessor:
    """
    A CSV data processor for loading, filtering, transforming, and saving CSV data.

    This class provides a fluent interface for common CSV operations with
    comprehensive error handling and data validation.

    Attributes:
        data: List of dictionaries representing CSV rows
        headers: List of column names from the CSV file
        filepath: Path to the currently loaded CSV file
    """

    def __init__(self):
        """Initialize an empty CSVProcessor."""
        self.data: List[Dict[str, str]] = []
        self.headers: List[str] = []
        self.filepath: Optional[Path] = None

    def load(self, filepath: str) -> 'CSVProcessor':
        """
        Load a CSV file into memory.

        Args:
            filepath: Path to the CSV file to load

        Returns:
            Self for method chaining

        Raises:
            FileNotFoundError: If the specified file doesn't exist
            ValueError: If the file is not a valid CSV or is empty
            PermissionError: If the file cannot be read due to permissions
        """
        path = Path(filepath)

        if not path.exists():
            raise FileNotFoundError(f"CSV file not found: {filepath}")

        if not path.is_file():
            raise ValueError(f"Path is not a file: {filepath}")

        try:
            with open(path, 'r', newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)

                # Validate headers exist
                if reader.fieldnames is None:
                    raise ValueError(f"CSV file has no headers: {filepath}")

                self.headers = list(reader.fieldnames)
                self.data = list(reader)

                if not self.data:
                    raise ValueError(f"CSV file is empty: {filepath}")

            self.filepath = path
            return self

        except PermissionError as e:
            raise PermissionError(f"Permission denied reading file: {filepath}") from e
        except csv.Error as e:
            raise ValueError(f"Invalid CSV format in file: {filepath}") from e

    def filter(self, condition: Callable[[Dict[str, str]], bool]) -> 'CSVProcessor':
        """
        Filter rows based on a condition function.

        Args:
            condition: A callable that takes a row (dict) and returns True to keep it

        Returns:
            Self for method chaining

        Raises:
            ValueError: If no data is loaded or condition is invalid
            TypeError: If condition is not callable
        """
        if not self.data:
            raise ValueError("No data loaded. Call load() first.")

        if not callable(condition):
            raise TypeError("Condition must be a callable function")

        try:
            self.data = [row for row in self.data if condition(row)]
        except Exception as e:
            raise ValueError(f"Error applying filter condition: {e}") from e

        return self

    def transform(self, column: str, func: Callable[[str], Any]) -> 'CSVProcessor':
        """
        Transform values in a specific column using a transformation function.

        Args:
            column: Name of the column to transform
            func: Function to apply to each value in the column

        Returns:
            Self for method chaining

        Raises:
            ValueError: If no data is loaded or column doesn't exist
            TypeError: If func is not callable
        """
        if not self.data:
            raise ValueError("No data loaded. Call load() first.")

        if column not in self.headers:
            raise ValueError(f"Column '{column}' not found in data. "
                           f"Available columns: {', '.join(self.headers)}")

        if not callable(func):
            raise TypeError("Transformation function must be callable")

        try:
            for row in self.data:
                row[column] = str(func(row[column]))
        except Exception as e:
            raise ValueError(f"Error applying transformation to column '{column}': {e}") from e

        return self

    def save(self, filepath: str, overwrite: bool = False) -> 'CSVProcessor':
        """
        Save the processed data to a CSV file.

        Args:
            filepath: Path where the CSV file should be saved
            overwrite: If True, overwrite existing file. Default is False.

        Returns:
            Self for method chaining

        Raises:
            ValueError: If no data is loaded or file already exists and overwrite=False
            PermissionError: If the file cannot be written due to permissions
        """
        if not self.data:
            raise ValueError("No data to save. Load and process data first.")

        path = Path(filepath)

        if path.exists() and not overwrite:
            raise ValueError(f"File already exists: {filepath}. "
                           "Set overwrite=True to replace it.")

        try:
            # Create parent directories if they don't exist
            path.parent.mkdir(parents=True, exist_ok=True)

            with open(path, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.headers)
                writer.writeheader()
                writer.writerows(self.data)

            return self

        except PermissionError as e:
            raise PermissionError(f"Permission denied writing file: {filepath}") from e
        except Exception as e:
            raise ValueError(f"Error saving CSV file: {e}") from e

    def get_data(self) -> List[Dict[str, str]]:
        """
        Get the current data as a list of dictionaries.

        Returns:
            Copy of the current data

        Raises:
            ValueError: If no data is loaded
        """
        if not self.data:
            raise ValueError("No data loaded. Call load() first.")

        return self.data.copy()

    def get_row_count(self) -> int:
        """
        Get the number of rows in the current data.

        Returns:
            Number of rows
        """
        return len(self.data)

    def __repr__(self) -> str:
        """String representation of the processor."""
        return (f"CSVProcessor(rows={len(self.data)}, "
                f"columns={len(self.headers)}, "
                f"file={self.filepath.name if self.filepath else 'None'})")


# Example usage
if __name__ == "__main__":
    # Create sample data for demonstration
    sample_csv = Path("sample_data.csv")
    with open(sample_csv, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['name', 'age', 'city'])
        writer.writerow(['Alice', '25', 'New York'])
        writer.writerow(['Bob', '17', 'Los Angeles'])
        writer.writerow(['Charlie', '30', 'Chicago'])
        writer.writerow(['Diana', '22', 'Houston'])

    # Demonstrate the processor
    processor = CSVProcessor()

    # Load, filter, transform, and save
    (processor
        .load('sample_data.csv')
        .filter(lambda row: int(row['age']) >= 18)  # Only adults
        .transform('name', str.upper)  # Uppercase names
        .save('processed_data.csv', overwrite=True))

    print(f"Processed {processor.get_row_count()} rows")
    print(f"Data: {processor.get_data()}")

    # Cleanup
    sample_csv.unlink()
    Path("processed_data.csv").unlink()
