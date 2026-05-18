import { Routes, Route, NavLink } from "react-router-dom";
import { Leaf, Camera, History, Activity } from "lucide-react";
import Dashboard from "./pages/Dashboard";
import Analyze from "./pages/Analyze";
import ScanHistory from "./pages/ScanHistory";
import ScanDetail from "./pages/ScanDetail";
import LiveCapture from "./pages/LiveCapture";

const navItems = [
  { to: "/", label: "Dashboard", icon: Activity, end: true },
  { to: "/analyze", label: "Analyze", icon: Leaf },
  { to: "/live", label: "Live Capture", icon: Camera },
  { to: "/history", label: "History", icon: History },
];

export default function App() {
  return (
    <div className="min-h-screen flex">
      {/* Sidebar */}
      <aside className="w-60 bg-gray-900 border-r border-gray-800 flex flex-col">
        <div className="p-6 border-b border-gray-800">
          <div className="flex items-center gap-2">
            <Leaf className="text-leaf-400" size={24} />
            <span className="font-bold text-lg text-white">RootHealth</span>
          </div>
          <p className="text-xs text-gray-500 mt-1">AI Soil Diagnostics</p>
        </div>
        <nav className="flex-1 p-4 space-y-1">
          {navItems.map(({ to, label, icon: Icon, end }) => (
            <NavLink
              key={to}
              to={to}
              end={end}
              className={({ isActive }) =>
                `flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                  isActive
                    ? "bg-leaf-900 text-leaf-300"
                    : "text-gray-400 hover:text-gray-200 hover:bg-gray-800"
                }`
              }
            >
              <Icon size={18} />
              {label}
            </NavLink>
          ))}
        </nav>
        <div className="p-4 border-t border-gray-800 text-xs text-gray-600">
          v1.0.0 — Soil Probe System
        </div>
      </aside>

      {/* Main content */}
      <main className="flex-1 overflow-auto">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/analyze" element={<Analyze />} />
          <Route path="/live" element={<LiveCapture />} />
          <Route path="/history" element={<ScanHistory />} />
          <Route path="/scans/:id" element={<ScanDetail />} />
        </Routes>
      </main>
    </div>
  );
}
