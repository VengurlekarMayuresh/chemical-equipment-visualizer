import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { NAV_ITEMS } from "./navConfig";

export default function Topbar() {
  const [open, setOpen] = useState(false);
  const navigate = useNavigate();
  const user = localStorage.getItem("user") || "User";

  const logout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    navigate("/login");
  };

  return (
    <>
      {/* TOPBAR */}
      <header className="h-16 bg-white shadow flex items-center justify-between px-4 md:px-6">
        
        {/* LEFT */}
        <div className="flex items-center gap-3">
          {/* HAMBURGER (mobile only) */}
          <button
            onClick={() => setOpen(true)}
            className="md:hidden text-2xl"
          >
            ☰
          </button>

          <h1 className="text-lg font-semibold text-primary">
            Chemical Equipment Visualizer
          </h1>
        </div>

        {/* RIGHT (desktop only) */}
        <div className="hidden md:flex items-center gap-6">
          <span className="text-sm text-gray-600">{user}</span>
          <button
            onClick={logout}
            className="text-sm text-red-500 hover:text-red-600"
          >
            Logout
          </button>
        </div>
      </header>

      {/* MOBILE DRAWER */}
      {open && (
        <div className="fixed inset-0 z-50 flex">
          
          {/* OVERLAY */}
          <div
            className="flex-1 bg-black/40"
            onClick={() => setOpen(false)}
          />

          {/* DRAWER */}
          <div className="w-64 bg-primary text-white p-6 space-y-4">
            <div className="text-xl font-bold mb-6">⚗️ ChemViz</div>

            {NAV_ITEMS.map(item => (
              <button
                key={item.name}
                onClick={() => {
                  navigate(item.path);
                  setOpen(false);
                }}
                className="flex items-center gap-3 w-full text-left px-3 py-2 rounded hover:bg-secondary"
              >
                <span>{item.icon}</span>
                <span>{item.name}</span>
              </button>
            ))}

            <hr className="border-white/20 my-4" />

            <button
              onClick={logout}
              className="text-red-400 hover:text-red-300"
            >
              Logout
            </button>
          </div>
        </div>
      )}
    </>
  );
}