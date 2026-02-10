
import FullAnalysisReport from "./FullAnalysisReport";
export default function ReportModal({ open, onClose, report }) {
  if (!open) return null;

  return (
    <div className="fixed inset-0 bg-black/40 z-50 flex justify-center items-start overflow-auto">
      <div className="bg-white w-full max-w-5xl m-6 rounded-xl p-6">
        <div className="flex justify-between mb-4">
          <h2 className="text-xl font-semibold">Complete Analysis Report</h2>
          <button onClick={onClose} className="text-sm text-red-600">
            Close
          </button>
        </div>

        <FullAnalysisReport report={report} />
      </div>
    </div>
  );
}