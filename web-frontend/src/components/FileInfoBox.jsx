export default function FileInfoBox({ fileInfo }) {
  if (!fileInfo) return null;

  const {
    total_rows,
    total_columns,
    equipment_types,
    equipment_type_counts,
  } = fileInfo;

  return (
    <div className="bg-white rounded-xl shadow p-4 sm:p-6">
      <h2 className="text-lg font-semibold text-primary mb-4">
        Dataset Overview
      </h2>

      {/* TOP STATS */}
      <div className="flex flex-wrap gap-4 mb-6">
        <StatCard title="Total Rows" value={total_rows} />
        <StatCard title="Total Columns" value={total_columns} />
        <StatCard
          title="Equipment Types"
          value={equipment_types.length}
        />
      </div>

      {/* TYPE COUNTS */}
      <div>
        <h3 className="text-sm font-medium text-gray-700 mb-2">
          Equipment Type Distribution
        </h3>

        <div className="flex flex-wrap gap-3">
          {Object.entries(equipment_type_counts).map(
            ([type, count]) => (
              <div
                key={type}
                className="px-3 py-2 rounded-lg bg-gray-100 text-sm"
              >
                <span className="font-medium">{type}</span>: {count}
              </div>
            )
          )}
        </div>
      </div>
    </div>
  );
}

/* -------------------------
   SMALL STAT CARD
------------------------- */
function StatCard({ title, value }) {
  return (
    <div className="flex-1 min-w-[160px] bg-gray-50 rounded-lg p-4">
      <p className="text-xs text-gray-500">{title}</p>
      <p className="text-xl font-semibold text-gray-800 mt-1">
        {value}
      </p>
    </div>
  );
}