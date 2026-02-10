import { useEffect, useRef, useState } from "react";
import html2pdf from "html2pdf.js";
import API from "../api/api";
import TabularPDFReport from "./TabularPDFReport";

export default function AutoPDFUploader({ report, datasetId }) {
    const reportRef = useRef();
    const [uploading, setUploading] = useState(false);
    const [uploaded, setUploaded] = useState(false); // Only upload once per datasetId

    useEffect(() => {
        if (!report || !datasetId || uploading || uploaded) return;

        const uploadPDF = async () => {
            setUploading(true);
            try {
                const element = reportRef.current;
                if (!element) return;

                console.log("Generating PDF for upload...");

                const opt = {
                    margin: 10,
                    filename: "Equipment_Analysis_Report.pdf",
                    image: { type: "jpeg", quality: 0.98 },
                    html2canvas: { scale: 2 },
                    jsPDF: { orientation: "portrait", unit: "mm", format: "a4" },
                };

                // Generate PDF as Blob
                const pdfBlob = await html2pdf().set(opt).from(element).output("blob");

                // Create FormData
                const formData = new FormData();
                formData.append("file", pdfBlob, "report.pdf");

                console.log("Uploading PDF...");

                // Upload to backend
                await API.post(`upload-pdf/${datasetId}/`, formData);

                console.log("PDF uploaded successfully!");
                setUploaded(true);
            } catch (error) {
                console.error("Failed to upload PDF:", error);
            } finally {
                setUploading(false);
            }
        };

        // Small delay to ensure rendering
        const timer = setTimeout(uploadPDF, 1000);
        return () => clearTimeout(timer);

    }, [report, datasetId, uploaded, uploading]);

    // If we have a new datasetId, reset uploaded state
    useEffect(() => {
        setUploaded(false);
    }, [datasetId]);

    if (!report) return null;

    // NOTE: html2canvas requires the element to be visible (not display: none).
    // We use absolute positioning to move it off-screen instead.
    return (
        <div style={{ position: "absolute", left: "-9999px", top: "-9999px" }}>
            <div ref={reportRef}>
                <TabularPDFReport report={report} />
            </div>
        </div>
    );
}
