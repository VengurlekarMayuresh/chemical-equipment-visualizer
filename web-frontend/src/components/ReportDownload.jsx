import { useRef, useState } from "react";
import html2pdf from "html2pdf.js";
import TabularPDFReport from "./TabularPDFReport";
import API from "../api/api";

export default function ReportDownload({ report, datasetId }) {
  const ref = useRef();
  const [downloading, setDownloading] = useState(false);

  const downloadServerPDF = async () => {
    try {
      setDownloading(true);
      console.log(`Requesting PDF for dataset: ${datasetId}`);

      // Extended timeout for large files (2 minutes)
      const response = await API.get(`download-pdf/${datasetId}/`, {
        responseType: 'blob',
        timeout: 120000
      });

      if (response.status === 200) {
        // Validate blob size - if too small, it might be an empty error
        if (response.data.size < 100) {
          throw new Error("Received empty PDF file from server.");
        }

        const url = window.URL.createObjectURL(new Blob([response.data]));
        const link = document.createElement('a');
        link.href = url;
        link.setAttribute('download', 'Equipment_Analysis_Report.pdf');
        document.body.appendChild(link);
        link.click();
        link.parentNode.removeChild(link);
      } else {
        throw new Error(`Unexpected status code: ${response.status}`);
      }

    } catch (error) {
      console.error("Download failed", error);
      const errMsg = error.message || "Unknown error";
      const status = error.response ? error.response.status : "N/A";

      alert(`Server PDF generation failed (Status: ${status}, Error: ${errMsg}). \n\nStarting client-side generation (WARNING: This may take a while for large files).`);
      downloadClientPDF();
    } finally {
      setDownloading(false);
    }
  };

  const downloadClientPDF = () => {
    if (!ref.current) return;

    const element = ref.current;
    const opt = {
      margin: 10,
      filename: "Equipment_Analysis_Report.pdf",
      image: { type: "jpeg", quality: 0.98 },
      html2canvas: { scale: 2 },
      jsPDF: { orientation: "portrait", unit: "mm", format: "a4" },
    };

    html2pdf().set(opt).from(element).save();
  };

  const handleDownload = () => {
    if (!datasetId) {
      alert("Error: Dataset ID is missing. Please re-upload the file.");
      return;
    }
    downloadServerPDF();
  };


  return (
    <>
      <button
        onClick={handleDownload}
        disabled={downloading}
        className="px-4 py-2 text-sm bg-slate-900 text-white rounded-lg hover:bg-slate-800 disabled:opacity-50 transition-colors flex items-center gap-2"
      >
        {downloading ? (
          <>
            <svg className="animate-spin h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
            Generating Full Report...
          </>
        ) : (
          "Download Full Report"
        )}
      </button>

      {/* Hidden container for client-side fallback/preview */}
      <div style={{ position: 'absolute', left: '-9999px', top: '-9999px', width: '1200px' }}>
        <div ref={ref}>
          {/* This component may show a summary for large files, but the server PDF download above will include everything. */}
          <TabularPDFReport report={report} />
        </div>
      </div>
    </>
  );
}