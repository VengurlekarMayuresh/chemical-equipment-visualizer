import pandas as pd

def analyze_chemical_equipment(file_obj):
    df = pd.read_csv(file_obj)

    # 🔥 Normalize column names
    df.columns = [c.strip().lower() for c in df.columns]

    equipment_col = "equipment name"
    type_col = "type"

    equipment_records = []
    type_groups = {}

    # -----------------------------
    # 1️⃣ Build equipment records + group by type
    # -----------------------------
    for _, row in df.iterrows():
        equipment = {
            "name": row[equipment_col],
            "type": row[type_col],
            "flowrate": float(row["flowrate"]),
            "pressure": float(row["pressure"]),
            "temperature": float(row["temperature"]),
        }

        equipment_records.append(equipment)

        eq_type = row[type_col]
        type_groups.setdefault(eq_type, []).append(equipment)

    # -----------------------------
    # 2️⃣ TYPE‑WISE AVERAGES (FOR GROUPED BAR CHART)
    # -----------------------------
    type_averages = {}

    for eq_type, items in type_groups.items():
        count = len(items)

        avg_flowrate = round(
            sum(i["flowrate"] for i in items) / count, 2
        )
        avg_pressure = round(
            sum(i["pressure"] for i in items) / count, 2
        )
        avg_temperature = round(
            sum(i["temperature"] for i in items) / count, 2
        )

        type_averages[eq_type] = {
            "flowrate": {
                "avg": avg_flowrate,
                "count": count,
            },
            "pressure": {
                "avg": avg_pressure,
                "count": count,
            },
            "temperature": {
                "avg": avg_temperature,
                "count": count,
            },
        }

    # -----------------------------
    # 3️⃣ TYPE → EQUIPMENT NAMES (FOR DYNAMIC UI)
    # -----------------------------
    type_equipment_map = {
        eq_type: [e["name"] for e in items]
        for eq_type, items in type_groups.items()
    }

    # -----------------------------
    # 4️⃣ FILE‑LEVEL INFO (YOU ALREADY PLANNED THIS)
    # -----------------------------
    file_info = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "equipment_types": list(type_groups.keys()),
        "equipment_type_counts": {
            eq_type: len(items)
            for eq_type, items in type_groups.items()
        },
    }

    # -----------------------------
    # ✅ FINAL RESPONSE
    # -----------------------------
    return {
        "file_info": file_info,
        "equipment_ordered": equipment_records,
        "type_averages": type_averages,
        "type_equipment_map": type_equipment_map,
    }