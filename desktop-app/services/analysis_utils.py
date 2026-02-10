import numpy as np

def analyze_dynamic_comparison(equipment_list, metric, type_name):
    """
    Analyzes equipment data for a specific metric and type.
    Replicates logic from web-frontend/src/components/analyzeDynamicComparison.jsx
    """
    if not equipment_list:
        return None

    values = [e.get(metric, 0) for e in equipment_list]
    
    if not values:
        return None

    min_val = min(values)
    max_val = max(values)
    avg_val = sum(values) / len(values)

    # ---- RANGE BUCKETING ----
    bucket_count = 4
    # Avoid division by zero if all values are same
    if max_val == min_val:
        range_size = 1 # Arbitrary non-zero
    else:
        range_size = (max_val - min_val) / bucket_count

    ranges = []
    for i in range(bucket_count):
        start = min_val + i * range_size
        end = max_val if i == bucket_count - 1 else start + range_size
        
        # Count items in this range
        # Logic: start <= x < end, except last bucket includes max
        count = 0
        for v in values:
            if i == bucket_count - 1:
                # Last bucket includes max
                if start <= v <= end: 
                    count += 1
                # Small epsilon for float logic if needed, but strict <= used in web
            else:
                if start <= v < end:
                    count += 1
        
        ranges.append({
            "label": f"{start:.1f} – {end:.1f}",
            "count": count
        })

    # ---- OUTLIER (IQR) ----
    sorted_values = sorted(values)
    n = len(sorted_values)
    
    # Calculate Q1, Q3
    q1 = np.percentile(sorted_values, 25)
    q3 = np.percentile(sorted_values, 75)
    iqr = q3 - q1

    lower_threshold = q1 - 1.5 * iqr
    upper_threshold = q3 + 1.5 * iqr

    outliers = [e for e in equipment_list if e.get(metric, 0) < lower_threshold or e.get(metric, 0) > upper_threshold]

    return {
        "stats": {
            "min": min_val,
            "max": max_val,
            "avg": avg_val
        },
        "ranges": ranges,
        "outliers": outliers,
        "thresholds": {
            "lower": lower_threshold,
            "upper": upper_threshold
        },
        "count": len(equipment_list),
        "metric": metric,
        "type": type_name
    }
