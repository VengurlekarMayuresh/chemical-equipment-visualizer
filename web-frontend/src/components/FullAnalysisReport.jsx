import React from 'react';

const MetricCard = ({ analysis }) => {
  const { metric, stats, ranges, thresholds, outliers, count } = analysis;

  return (
    <div className="bg-white border border-slate-200 rounded-2xl overflow-hidden shadow-sm flex flex-col">
      {/* CARD HEADER */}
      <div className="px-5 py-4 border-b border-slate-100 bg-slate-50/50">
        <div className="flex justify-between items-start">
          <div>
            <h4 className="text-sm font-bold text-slate-800 capitalize tracking-tight">
              {metric.replace(/_/g, ' ')}
            </h4>
            <p className="text-[10px] text-slate-500 font-medium uppercase tracking-widest mt-0.5">
              {count} Units Analyzed
            </p>
          </div>
          <span className="bg-indigo-100 text-indigo-700 text-[10px] font-bold px-2 py-1 rounded-md uppercase">
            Metric
          </span>
        </div>
      </div>

      <div className="p-5 space-y-6 flex-1">
        {/* STATS GRID */}
        <div className="grid grid-cols-3 gap-2">
          {[
            { label: "Min", val: stats.min, color: "text-slate-600" },
            { label: "Avg", val: stats.avg, color: "text-indigo-600" },
            { label: "Max", val: stats.max, color: "text-slate-600" },
          ].map((s) => (
            <div key={s.label} className="bg-slate-50 rounded-lg p-2 text-center border border-slate-100">
              <p className="text-[9px] uppercase font-bold text-slate-400 mb-0.5">{s.label}</p>
              <p className={`text-sm font-bold ${s.color}`}>
                {typeof s.val === 'number' ? s.val.toFixed(1) : s.val}
              </p>
            </div>
          ))}
        </div>

        {/* DISTRIBUTION BARS */}
        <div>
          <p className="text-[11px] font-bold text-slate-700 mb-3 uppercase tracking-tight">Range Distribution</p>
          <div className="space-y-2.5">
            {ranges.map((r, i) => {
              const percentage = (r.count / count) * 100;
              return (
                <div key={i} className="group">
                  <div className="flex justify-between text-[11px] mb-1">
                    <span className="text-slate-500 group-hover:text-slate-800 transition-colors">{r.label}</span>
                    <span className="font-bold text-slate-700">{r.count}</span>
                  </div>
                  <div className="h-1.5 w-full bg-slate-100 rounded-full overflow-hidden">
                    <div 
                      className="h-full bg-indigo-500/80 rounded-full transition-all duration-500" 
                      style={{ width: `${percentage}%` }}
                    />
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* OUTLIER SECTION */}
        <div className="mt-auto pt-4 border-t border-slate-100">
          <div className="flex items-center justify-between mb-2">
            <p className="text-[11px] font-bold text-slate-700 uppercase">Outliers</p>
            <span className="text-[9px] font-mono text-slate-400">
              IQR: {thresholds.lower.toFixed(1)}-{thresholds.upper.toFixed(1)}
            </span>
          </div>

          {outliers.length === 0 ? (
            <div className="py-2 px-3 bg-emerald-50 rounded-lg border border-emerald-100 flex items-center gap-2">
              <div className="h-1.5 w-1.5 rounded-full bg-emerald-500 shadow-[0_0_8px_rgba(16,185,129,0.6)]" />
              <span className="text-[11px] text-emerald-700 font-medium">Within nominal range</span>
            </div>
          ) : (
            <div className="max-h-24 overflow-y-auto space-y-1.5 pr-1 custom-scrollbar">
              {outliers.map((o, idx) => (
                <div key={idx} className="flex justify-between items-center p-2 bg-rose-50 border border-rose-100 rounded-md">
                  <span className="text-[11px] font-semibold text-rose-900 truncate mr-2">{o.name}</span>
                  <span className="text-[11px] font-bold text-rose-600 tabular-nums bg-white px-1.5 py-0.5 rounded shadow-sm border border-rose-100">
                    {o[metric]}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default function FullAnalysisReport({ report }) {
  if (!report) return null;

  return (
    <div className="max-w-7xl mx-auto p-6 bg-slate-50 min-h-screen font-sans">
      {/* REPORT HEADER */}
      <header className="mb-10 text-center md:text-left">
        <h1 className="text-3xl font-extrabold text-slate-900 tracking-tight">Technical Analysis Report</h1>
        <p className="text-slate-500 mt-2 font-medium">Comprehensive equipment performance and outlier detection.</p>
      </header>

      <div className="space-y-16">
        {report.map(({ type, analyses }) => (
          <section key={type} className="animate-in fade-in slide-in-from-bottom-4 duration-700">
            {/* SECTION DIVIDER */}
            <div className="flex items-center gap-4 mb-6">
              <h2 className="text-lg font-bold text-slate-800 whitespace-nowrap">
                Equipment: <span className="text-indigo-600">{type}</span>
              </h2>
              <div className="h-px w-full bg-slate-200" />
            </div>

            {/* METRICS GRID */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {analyses.map((a) => (
                <MetricCard key={a.metric} analysis={a} />
              ))}
            </div>
          </section>
        ))}
      </div>
    </div>
  );
}