import { useEffect, useState } from "react";
import API from "../api/api";
import {  FileText, Download, BarChart2, Calendar } from "lucide-react"; // Optional: lucide-react for icons
import FullAnalysisReport from "../components/FullAnalysisReport";

export default function History() {
  const [history, setHistory] = useState([]);
  const [selectedReport, setSelectedReport] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchHistory();
  }, []);

  async function fetchHistory() {
    setLoading(true);
    try {
      const { data } = await API.get("history/");
      setHistory(data);
    } catch (error) {
      console.error("Failed to fetch history", error);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-slate-50 p-8">
      <div className="max-w-5xl mx-auto">
        {/* HEADER */}
        <div className="flex justify-between items-center mb-8">
          <div>
            <h1 className="text-3xl font-bold text-slate-900">Analysis History</h1>
            <p className="text-slate-500 mt-1">Review and manage your previously processed datasets.</p>
          </div>
          <div className="bg-white px-4 py-2 rounded-lg shadow-sm border text-sm font-medium text-slate-600">
            Total Reports: {history.length}
          </div>
        </div>

        {/* LOADING STATE */}
        {loading && (
          <div className="flex flex-col items-center justify-center py-20 space-y-4">
            <div className="animate-spin rounded-full h-10 w-10 border-b-2 border-indigo-600"></div>
            <p className="text-slate-500 animate-pulse">Retrieving your archives...</p>
          </div>
        )}

        {/* EMPTY STATE */}
        {!loading && history.length === 0 && (
          <div className="bg-white border-2 border-dashed rounded-2xl p-12 text-center">
            <div className="bg-slate-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
              <FileText className="text-slate-400" />
            </div>
            <h3 className="text-lg font-medium text-slate-900">No history found</h3>
            <p className="text-slate-500">Upload your first dataset to see it listed here.</p>
          </div>
        )}

        {/* GRID LIST */}
        <div className="grid gap-4">
          {history.map((item) => (
            <div
              key={item.id}
              className="group bg-white border border-slate-200 rounded-2xl p-5 hover:shadow-md transition-all duration-200"
            >
              <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                <div className="flex items-start gap-4">
                  <div className="bg-indigo-50 p-3 rounded-xl group-hover:bg-indigo-100 transition-colors">
                    <BarChart2 className="w-6 h-6 text-indigo-600" />
                  </div>
                  <div>
                    <h2 className="font-bold text-slate-800 text-lg decoration-indigo-500 underline-offset-4 group-hover:underline">
                      {item.file_name}
                    </h2>
                    <div className="flex items-center gap-3 mt-1 text-sm text-slate-500">
                      <span className="flex items-center gap-1">
                        <Calendar className="w-3.5 h-3.5" />
                        {new Date(item.uploaded_at).toLocaleDateString()}
                      </span>
                      <span>•</span>
                      <span className="font-medium text-slate-700">
                        {item.summary?.totalRows?.toLocaleString()} rows
                      </span>
                      <span>•</span>
                      <span className="font-medium text-slate-700">
                        {item.summary?.totalColumns} columns
                      </span>
                    </div>
                  </div>
                </div>

                <div className="flex items-center gap-2">
                

                  <button
                    onClick={async () => {
                      try {
                        const response = await API.get(`download-csv/${item.id}/`, {
                          responseType: 'blob',
                        });
                        const url = window.URL.createObjectURL(new Blob([response.data]));
                        const link = document.createElement('a');
                        link.href = url;
                        link.setAttribute('download', item.file_name);
                        document.body.appendChild(link);
                        link.click();
                        link.remove();
                      } catch (error) {
                        console.error("Download failed", error);
                        alert("Failed to download CSV");
                      }
                    }}
                    className="flex items-center gap-2 px-4 py-2 text-sm font-semibold text-slate-700 bg-slate-100 hover:bg-slate-200 rounded-lg transition-colors cursor-pointer"
                  >
                    <Download className="w-4 h-4" />
                    CSV
                  </button>
                  <button
                    onClick={async () => {
                      try {
                        const response = await API.get(`download-pdf/${item.id}/`, {
                          responseType: 'blob',
                        });
                        const url = window.URL.createObjectURL(new Blob([response.data]));
                        const link = document.createElement('a');
                        link.href = url;
                        link.setAttribute('download', `${item.file_name}_report.pdf`);
                        document.body.appendChild(link);
                        link.click();
                        link.remove();
                      } catch (error) {
                        console.error("Download failed", error);
                        alert("Failed to download PDF report. It might not exist for old files.");
                      }
                    }}
                    className="flex items-center gap-2 px-4 py-2 text-sm font-semibold text-red-700 bg-red-50 hover:bg-red-100 rounded-lg transition-colors cursor-pointer"
                  >
                    <FileText className="w-4 h-4" />
                    PDF
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* ANALYSIS MODAL */}
      {selectedReport && (
        <div className="fixed inset-0 bg-slate-900/60 backdrop-blur-sm z-50 flex items-center justify-center p-4 md:p-10">
          <div className="bg-white w-full max-w-6xl max-h-[90vh] rounded-2xl shadow-2xl flex flex-col overflow-hidden">
            <div className="flex justify-between items-center p-6 border-b bg-slate-50">
              <div>
                <h2 className="text-xl font-bold text-slate-900">Analysis Preview</h2>
                <p className="text-sm text-slate-500">Full breakdown of your dataset metrics</p>
              </div>
              <button
                onClick={() => setSelectedReport(null)}
                className="p-2 hover:bg-slate-200 rounded-full transition-colors text-slate-500 font-bold"
              >
                ✕
              </button>
            </div>

            <div className="overflow-auto p-6 flex-1 bg-white">
              <FullAnalysisReport report={selectedReport} />
            </div>

            <div className="p-4 border-t bg-slate-50 text-right">
              <button
                onClick={() => setSelectedReport(null)}
                className="px-6 py-2 bg-slate-900 text-white rounded-lg font-medium hover:bg-slate-800 transition-all"
              >
                Done
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}