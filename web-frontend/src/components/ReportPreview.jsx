import { useRef } from "react";
import FullAnalysisReport from "./FullAnalysisReport";
import ReportDownload from "./ReportDownload";

export default function ReportPreview({ report, datasetId }) {
  const reportRef = useRef();

  return (
    <div className="bg-white rounded-xl shadow p-6">

      <div className="flex justify-end mb-4 gap-3">
        <ReportDownload report={report} datasetId={datasetId} />
      </div>


      <div ref={reportRef}>
        <FullAnalysisReport report={report} />
      </div>
    </div>
  );
}