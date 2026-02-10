import { useState } from "react";
import API from "../api/api"; // This already has the auth interceptor
// import { supabase } from "../supabaseClient"; // No longer needed for direct upload
// import { v4 as uuidv4 } from "uuid"; // No longer needed

export default function UploadCSV({ setData }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const uploadFile = async () => {
    if (!file) {
      alert("Please select a CSV file");
      return;
    }

    try {
      setLoading(true);

      const formData = new FormData();
      formData.append("file", file);

      // We use the authenticated API instance
      const res = await API.post("upload-csv/", formData);

      console.log("Upload response:", res.data);

      // Update dashboard with analysis result
      setData(res.data);
    } catch (err) {
      console.error(err);
      alert("Upload failed: " + (err.response?.statusText || err.message || "Error"));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="w-full max-w-xl mx-auto">
      {/* Upload Card */}
      <div className="border-2 border-dashed border-gray-300 rounded-xl p-6 sm:p-8 text-center bg-gray-50 hover:bg-gray-100 transition">
        {/* Icon */}
        <div className="text-4xl mb-3">📄</div>

        {/* Text */}
        <h3 className="text-base sm:text-lg font-semibold text-gray-800">
          Upload CSV File
        </h3>
        <p className="text-sm text-gray-500 mt-1">
          Only .csv files are supported
        </p>

        {/* File Input */}
        <label className="mt-4 inline-block cursor-pointer">
          <input
            type="file"
            accept=".csv"
            className="hidden"
            onChange={(e) => setFile(e.target.files[0])}
          />
          <span className="inline-flex items-center px-4 py-2 mt-3 text-sm font-medium text-white bg-primary rounded-lg hover:bg-primary/90 transition">
            Choose File
          </span>
        </label>

        {/* Selected File */}
        {file && (
          <div className="mt-3 text-sm text-gray-700 truncate">
            Selected: <span className="font-medium">{file.name}</span>
          </div>
        )}

        {/* Upload Button */}
        <button
          onClick={uploadFile}
          disabled={loading}
          className={`mt-6 w-full mx-2 sm:w-auto px-6 py-2 rounded-lg text-sm font-medium transition
            ${loading
              ? "bg-gray-400 cursor-not-allowed"
              : "bg-secondary text-white hover:bg-secondary/90"
            }`}
        >
          {loading ? "Uploading..." : "Upload & Analyze"}
        </button>
      </div>
    </div>
  );
}
