import { useState, useMemo } from "react";

import Sidebar from "../layout/Sidebar";
import Topbar from "../layout/Topbar";

import HeroCarousel from "../components/HeroCarousel";
import UploadCSV from "../components/UploadCSV";
import DynamicComparisonChart from "../components/DynamicComparisonChart";
import TypeWiseAverageChart from "../components/TypeWiseAverageChart";
import FileInfoBox from "../components/FileInfoBox";
import ReportModal from "../components/ReportModal";
import analyzeDynamicComparison from "../components/analyzeDynamicComparison";
import ReportPreview from "../components/ReportPreview";
import AutoPDFUploader from "../components/AutoPDFUploader";

// import BoxPlot from "../components/BoxPlot"; // enable later

export default function Dashboard() {
  const [data, setData] = useState(null);

  function generateTypeInsight(typeAverages) {
    let maxFlow = { type: null, value: -Infinity };
    let maxTemp = { type: null, value: -Infinity };

    Object.entries(typeAverages).forEach(([type, metrics]) => {
      if (metrics.flowrate.avg > maxFlow.value) {
        maxFlow = { type, value: metrics.flowrate.avg };
      }
      if (metrics.temperature.avg > maxTemp.value) {
        maxTemp = { type, value: metrics.temperature.avg };
      }
    });

    return `Among all equipment types, ${maxFlow.type} shows the highest average flowrate, while ${maxTemp.type} operates at the highest average temperature.`;
  }
  const [showReport, setShowReport] = useState(false);
  const fullReport = useMemo(() => {
    if (!data?.equipment_ordered) return null;

    const grouped = {};
    data.equipment_ordered.forEach((e) => {
      grouped[e.type] ||= [];
      grouped[e.type].push(e);
    });

    const metrics = ["flowrate", "pressure", "temperature"];

    return Object.entries(grouped).map(([type, equipment]) => ({
      type,
      analyses: metrics.map((metric) =>
        analyzeDynamicComparison(equipment, metric, type),
      ),
    }));
  }, [data]);

  return (
    <div className="flex min-h-screen bg-bg overflow-hidden">
      <Sidebar />

      <div className="flex-1 flex flex-col min-w-0 overflow-hidden md:ml-64">
        <Topbar />

        <main className="flex-1 overflow-y-auto overflow-x-hidden p-3 sm:p-4 md:p-6 space-y-8">
          {/* HERO */}
          <HeroCarousel />

          {/* UPLOAD */}
          <section className="bg-white rounded-xl shadow p-4 sm:p-6">
            <h2 className="text-lg font-semibold text-primary mb-3">
              Upload Equipment CSV
            </h2>
            <UploadCSV setData={setData} />
          </section>

          {/* ANALYTICS */}
          {data && (
            <>
              {/* 1️⃣ FILE INFO */}
              {data.file_info && <FileInfoBox fileInfo={data.file_info} />}

              {/* 2️⃣ TYPE‑WISE AVERAGES */}
              {data.type_averages && (
                <section className="bg-white rounded-xl shadow p-4 sm:p-6">
                  <h2 className="text-lg font-semibold text-primary mb-3">
                    Type‑wise Average Metrics
                  </h2>

                  <div className="relative h-[320px] sm:h-[380px] md:h-[420px]">
                    <TypeWiseAverageChart data={data.type_averages} />
                  </div>

                  <p className="mt-4 text-sm text-gray-600">
                    {generateTypeInsight(data.type_averages)}
                  </p>
                </section>
              )}

              {/* 3️⃣ DYNAMIC COMPARISON */}
              {data.equipment_ordered?.length > 0 && (
                <section className="bg-white rounded-xl shadow p-4 sm:p-6">
                  <DynamicComparisonChart
                    equipment={data.equipment_ordered}
                    setShowReport={setShowReport}
                  />
                </section>
              )}

              <ReportModal
                open={showReport}
                onClose={() => setShowReport(false)}
                report={fullReport}
              />
              <ReportPreview
                report={fullReport}
                datasetId={data.dataset_id}
              />

              {/* Auto PDF Uploader Removed - Relying on Server Generation for reliability */}
            </>
          )}
        </main>
      </div>
    </div>
  );
}
