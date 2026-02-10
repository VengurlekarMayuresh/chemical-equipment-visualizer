import { NavLink } from "react-router-dom";
import { NAV_ITEMS } from "./navConfig";

export default function Sidebar() {
  return (
    <aside className="hidden md:flex fixed left-0 top-0 bottom-0 w-64 bg-primary text-white flex-col z-50">
      {/* LOGO */}
      <div className="h-16 flex items-center justify-center border-b border-white/10">
        <span className="text-xl font-bold">⚗️ ChemViz</span>
      </div>

      {/* NAV */}
      <nav className="flex-1 px-4 py-6 space-y-2 overflow-y-auto">
        {NAV_ITEMS.map(item => (
          <NavLink
            key={item.name}
            to={item.path}
            className={({ isActive }) =>
              `flex items-center gap-3 px-4 py-3 rounded-lg transition
              ${
                isActive
                  ? "bg-secondary text-white"
                  : "text-gray-300 hover:bg-primary/60 hover:text-white"
              }`
            }
          >
            <span>{item.icon}</span>
            <span className="text-sm font-medium">{item.name}</span>
          </NavLink>
        ))}
      </nav>
    </aside>
  );
}