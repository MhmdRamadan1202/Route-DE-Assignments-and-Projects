"""sales_analysis.py - read, summarise and save daily sales data."""
import numpy as np


def read_valid_sales(path):
    """Read *path* and return a float NumPy array that holds only positive numbers.

    Invalid lines (text, blank lines, zero, negative numbers) are skipped with
    a clear message. A missing file returns an empty float array.
    """
    valid = []
    try:
        with open(path, "r") as file:
            for line_number, raw_line in enumerate(file, start=1):
                text = raw_line.strip()
                try:
                    value = float(text)          
                except ValueError:
                    print(f"Line {line_number}: skipped {text!r} - not a valid number.")
                    continue

                if np.isfinite(value) and value > 0:
                    valid.append(value)
                else:
                    print(f"Line {line_number}: skipped {text!r} - sales must be greater than zero.")
    except FileNotFoundError:
        print(f"File '{path}' was not found - returning an empty array.")
        return np.array([], dtype=float)

    return np.array(valid, dtype=float)


def calculate_statistics(values):
    """Return a dictionary with count, total, mean, minimum and maximum of *values*."""
    values = np.asarray(values, dtype=float)

    if values.size == 0:
        # Empty array: do NOT call mean/min/max (min and max would raise an error)
        return {"count": 0, "total": 0.0, "mean": None, "minimum": None, "maximum": None}

    return {
        "count": int(values.size),
        "total": float(values.sum()),
        "mean": float(values.mean()),
        "minimum": float(values.min()),
        "maximum": float(values.max()),
    }


def save_report(path, statistics):
    """Write each statistic on its own line. Return True on success, False on OSError."""
    try:
        with open(path, "w") as file:
            for name, value in statistics.items():
                file.write(f"{name}: {value}\n")
    except OSError as error:
        print(f"Could not save the report to '{path}': {error}")
        return False

    return True
