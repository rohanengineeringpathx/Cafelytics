import {
  LayoutDashboard,
  ShoppingCart,
  Coffee,
  Package,
  ChartNoAxesCombined,
  FileText,
  Settings,
  LogOut,
} from "lucide-react";

interface SidebarProps {
  activePage: string;
  onNavigate: (page: string) => void;
}

const menuItems = [
  { name: "Overview", icon: LayoutDashboard },
  { name: "Sales", icon: ShoppingCart },
  { name: "Products", icon: Coffee },
  { name: "Inventory", icon: Package },
  { name: "Forecasting", icon: ChartNoAxesCombined },
  { name: "Reports", icon: FileText },
];

export default function Sidebar({
  activePage,
  onNavigate,
}: SidebarProps) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">
          <Coffee size={25} />
        </div>
        <div>
          <h2>Cafelytics</h2>
          <span>Business Intelligence</span>
        </div>
      </div>

      <div className="menu-label">MAIN MENU</div>

      <nav className="sidebar-menu">
        {menuItems.map((item) => {
          const Icon = item.icon;

          return (
            <button
              key={item.name}
              className={`nav-item ${
                activePage === item.name ? "active" : ""
              }`}
              onClick={() => onNavigate(item.name)}
            >
              <Icon size={19} />
              <span>{item.name}</span>
            </button>
          );
        })}
      </nav>

      <div className="sidebar-bottom">
        <button
          className={`nav-item ${
            activePage === "Settings" ? "active" : ""
          }`}
          onClick={() => onNavigate("Settings")}
        >
          <Settings size={19} />
          <span>Settings</span>
        </button>

        <div className="profile-card">
          <div className="avatar">AD</div>
          <div className="profile-info">
            <strong>Admin User</strong>
            <span>Administrator</span>
          </div>
          <LogOut size={17} className="logout-icon" />
        </div>
      </div>
    </aside>
  );
}