// ⬇️ PUT THIS AT THE VERY TOP OF THE FILE
// ABOVE `export default function DynamicComparisonChart(...)`

export default function analyzeDynamicComparison(equipment, metric, type) {
  if (!equipment || equipment.length === 0) return null;

  const values = equipment.map(e => e[metric]);

  const min = Math.min(...values);
  const max = Math.max(...values);
  const avg = (values.reduce((a, b) => a + b, 0) / values.length).toFixed(2);

  // ---- RANGE BUCKETING ----
  const bucketCount = 4;
  const rangeSize = (max - min) / bucketCount;

  const ranges = Array.from({ length: bucketCount }, (_, i) => {
    const start = min + i * rangeSize;
    const end = i === bucketCount - 1 ? max : start + rangeSize;

    return {
      label: `${start.toFixed(1)} – ${end.toFixed(1)}`,
      count: equipment.filter(e => {
        // Last bucket includes max value
        if (i === bucketCount - 1) {
          return e[metric] >= start && e[metric] <= end;
        }
        return e[metric] >= start && e[metric] < end;
      }).length,
    };
  });

  // ---- OUTLIER (IQR) ----
  const sorted = [...values].sort((a, b) => a - b);
  const q1 = sorted[Math.floor(sorted.length * 0.25)];
  const q3 = sorted[Math.floor(sorted.length * 0.75)];
  const iqr = q3 - q1;

  const lower = q1 - 1.5 * iqr;
  const upper = q3 + 1.5 * iqr;

  const outliers = equipment.filter(
    e => e[metric] < lower || e[metric] > upper
  );

  return {
    stats: { min, max, avg },
    ranges,
    outliers,
    thresholds: { lower, upper },
    count: equipment.length,
    metric,
    type,
  };
}