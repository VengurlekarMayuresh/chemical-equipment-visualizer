import React from 'react';

export default function TabularPDFReport({ report }) {
  console.log("TabularPDFReport received:", report);

  if (!report) {
    console.error("Report is null or undefined");
    return null;
  }

  if (report.length === 0) {
    console.error("Report array is empty");
    return null;
  }

  // Calculate total data size for logging/check, but NO LIMITS APPLIED
  const totalCount = report.reduce((sum, r) => sum + (r.analyses[0]?.count || 0), 0);
  const isVeryLarge = totalCount > 5000;

  // UNLIMITED: Show all data as requested
  const reportToShow = report;

  return (
    <div className="bg-white text-black text-sm font-sans" id="pdf-report">

      {/* NO BANNER - User requested removal of all tags/limits */}

      {reportToShow.map(({ type, analyses }, index) => (
        /* Force a new page for every equipment type except the first one */
        <div
          key={type}
          className={`p-10 ${index !== 0 ? 'break-before-page' : ''}`}
          style={{ pageBreakBefore: index !== 0 ? 'always' : 'auto' }}
        >

          {/* HEADER (Repeated on each new equipment page) */}
          <div className="border-b-2 border-black pb-4 mb-8 flex justify-between items-end">
            <div>
              <h1 className="text-xl font-bold uppercase tracking-tight">Performance Analysis Report</h1>
              <p className="text-[10px] text-gray-500 font-mono mt-1">
                Ref: {type.toUpperCase()} | Generated: {new Date().toLocaleDateString()}
              </p>
            </div>
            <div className="text-right">

            </div>
          </div>

          <h2 className="text-2xl font-black mb-6">
            Equipment Type: <span className="text-blue-800">{type}</span>
          </h2>

          {analyses.map((a) => (
            <div key={a.metric} className="mb-10 mb-8 break-inside-avoid" style={{ pageBreakInside: 'avoid' }}>

              <div className="bg-gray-100 p-2 mb-2">
                <h3 className="font-bold uppercase text-xs tracking-widest">
                  Metric: {a.metric.replace(/_/g, ' ')}
                </h3>
              </div>

              {/* STATS TABLE */}
              <table className="w-full border border-black border-collapse mb-4 tabular-nums">
                <thead>
                  <tr className="bg-gray-50 text-[10px] uppercase">
                    <th className="border border-black px-3 py-2 text-left">Minimum</th>
                    <th className="border border-black px-3 py-2 text-left">Average</th>
                    <th className="border border-black px-3 py-2 text-left">Maximum</th>
                    <th className="border border-black px-3 py-2 text-left">Total Count</th>
                  </tr>
                </thead>
                <tbody>
                  <tr className="text-sm">
                    <td className="border border-black px-3 py-2">{a.stats.min.toFixed(2)}</td>
                    <td className="border border-black px-3 py-2 font-bold">{a.stats.avg}</td>
                    <td className="border border-black px-3 py-2">{a.stats.max.toFixed(2)}</td>
                    <td className="border border-black px-3 py-2">{a.count}</td>
                  </tr>
                </tbody>
              </table>

              {/* RANGE DISTRIBUTION TABLE */}
              <div className="grid grid-cols-1 gap-0 mb-4">
                <table className="w-full border border-black border-collapse tabular-nums">
                  <thead>
                    <tr className="bg-gray-50 text-[10px] uppercase">
                      <th className="border border-black px-3 py-2 text-left">Range Distribution</th>
                      <th className="border border-black px-3 py-2 text-center w-32">Units</th>
                    </tr>
                  </thead>
                  <tbody>
                    {a.ranges.map((r, i) => (
                      <tr key={i} className="text-xs">
                        <td className="border border-black px-3 py-1.5">{r.label}</td>
                        <td className="border border-black px-3 py-1.5 text-center">{r.count}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {/* OUTLIERS TABLE */}
              <table className="w-full border border-black border-collapse tabular-nums">
                <thead>
                  <tr className="bg-gray-50">
                    <th colSpan="2" className="border border-black px-3 py-2 text-left">
                      <div className="flex justify-between items-center">
                        <span className="text-xs font-bold uppercase">Outliers</span>
                        <span className="text-[10px] font-normal uppercase italic">
                          Threshold: {a.thresholds.lower.toFixed(2)} – {a.thresholds.upper.toFixed(2)}
                        </span>
                      </div>
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {a.outliers.length === 0 ? (
                    <tr>
                      <td colSpan="2" className="border border-black px-3 py-4 text-center text-gray-500 italic">
                        No outliers detected within specified thresholds.
                      </td>
                    </tr>
                  ) : (
                    <>
                      <tr className="text-[10px] uppercase font-bold text-gray-600">
                        <td className="border border-black px-3 py-1">Equipment Name</td>
                        <td className="border border-black px-3 py-1 text-center w-32">Recorded Value</td>
                      </tr>
                      {/* Show ALL outliers - NO LIMITS */}
                      {a.outliers.map((o) => (
                        <tr key={o.name} className="text-xs">
                          <td className="border border-black px-3 py-1.5 font-medium">{o.name}</td>
                          <td className="border border-black px-3 py-1.5 text-center font-bold text-red-700">
                            {o[a.metric]}
                          </td>
                        </tr>
                      ))}
                    </>
                  )}
                </tbody>
              </table>
            </div>
          ))}

          {/* PAGE FOOTER */}
          <div className="mt-auto pt-8 text-center text-[10px] text-gray-400 uppercase tracking-[0.2em]">
            End of Analysis for {type} — Page {index + 1}
          </div>
        </div>
      ))}

      {/* GLOBAL CSS FOR PRINTING */}
      <style dangerouslySetInnerHTML={{
        __html: `
        @media print {
          @page { size: A4 portrait; margin: 0; }
          body { margin: 0; -webkit-print-color-adjust: exact; } 
          .break-before-page { page-break-before: always !important; }
        }
      `}} />
    </div>
  );
}