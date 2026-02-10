import pandas as pd
from typing import Dict, Any


def analyze_csv(file_obj) -> Dict[str, Any]:
    """
    Analyze any CSV file and return dataset metadata + column-wise summary.

    Args:
        file_obj: Uploaded CSV file (InMemoryUploadedFile)

    Returns:
        dict with:
        - row_count
        - column_count
        - summary (per-column insights)
    """

    # Read CSV safely
    df = pd.read_csv(file_obj)

    row_count = int(len(df))
    column_count = int(len(df.columns))

    summary = {}

    for column in df.columns:
        col_data = df[column]

        # Numeric column analysis
        if pd.api.types.is_numeric_dtype(col_data):
            summary[column] = {
                "type": "numeric",
                "count": int(col_data.count()),
                "missing": int(col_data.isna().sum()),
                "mean": round(float(col_data.mean()), 2) if col_data.count() else None,
                "min": round(float(col_data.min()), 2) if col_data.count() else None,
                "max": round(float(col_data.max()), 2) if col_data.count() else None,
            }

        # Non-numeric column analysis
        else:
            summary[column] = {
                "type": "categorical",
                "count": int(col_data.count()),
                "missing": int(col_data.isna().sum()),
                "unique_values": int(col_data.nunique()),
                "top_values": col_data.value_counts().head(5).to_dict(),
            }

    return {
        "row_count": row_count,
        "column_count": column_count,
        "summary": summary,
    }