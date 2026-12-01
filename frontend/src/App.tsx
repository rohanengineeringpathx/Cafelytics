import { useState } from "react";
import Products from "./pages/Products";
import Inventory from "./pages/Inventory";

import {
  IndianRupee,
  ShoppingBag,
  Coffee,
  AlertTriangle,
  Search,
  Bell,
  CalendarDays,
  Download,
} from "lucide-react";

import {
  ResponsiveContainer,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from "recharts";

import Sidebar from "./components/Sidebar";
import StatCard from "./components/StatCard";
import { salesData, transactions } from "./data/dashboardData";

import "./App.css";
import Sales from "./pages/Sales";

function App() {
  const [activePage, setActivePage] = useState("Overview");

  const formatCurrency = (value: number) =>
    `₹${value.toLocaleString("en-IN")}`;

  return (
    <div className="app-layout">
      <Sidebar
        activePage={activePage}
        onNavigate={setActivePage}
      />

      <main className="main-content">
        <header className="topbar">
          <div>
            <h2>{activePage}</h2>
            <p>Welcome back! Here's what's happening today.</p>
          </div>

          <div className="topbar-actions">
            <div className="search-box">
              <Search size={18} />
              <input placeholder="Search anything..." />
            </div>

            <button className="icon-button" aria-label="Notifications">
              <Bell size={20} />
              <span className="notification-dot" />
            </button>

            <div className="top-avatar">AD</div>
          </div>
        </header>

        {activePage === "Inventory" ? (
          <Inventory />
        ) : activePage === "Sales" ? (
          <Sales />
        ) : activePage === "Products" ? (
            <Products />

        ) : activePage === "Overview" ? (
          <>
            <section className="welcome-section">
              <div>
                <h1>Business Overview</h1>
                <p>
                  Track your cafe performance and make smarter decisions.
                </p>
              </div>

              <button className="date-button">
                <CalendarDays size={17} />
                Last 7 Days
              </button>
            </section>

            <section className="stats-grid">
              <StatCard
                title="Total Revenue"
                value="₹46,590"
                change="+12.5%"
                positive={true}
                icon={<IndianRupee size={21} />}
              />

              <StatCard
                title="Total Orders"
                value="374"
                change="+8.2%"
                positive={true}
                icon={<ShoppingBag size={21} />}
              />

              <StatCard
                title="Total Products"
                value="28"
                change="+4.3%"
                positive={true}
                icon={<Coffee size={21} />}
              />

              <StatCard
                title="Low Stock Alerts"
                value="05"
                change="2 more"
                positive={false}
                icon={<AlertTriangle size={21} />}
              />
            </section>

            <section className="dashboard-grid">
              <div className="panel sales-panel">
                <div className="panel-header">
                  <div>
                    <h3>Sales Overview</h3>
                    <p>Revenue performance over the last 7 days</p>
                  </div>

                  <button className="export-button">
                    <Download size={16} />
                    Export
                  </button>
                </div>

                <div className="chart-container">
                  <ResponsiveContainer width="100%" height="100%">
                    <AreaChart
                      data={salesData}
                      margin={{
                        top: 15,
                        right: 10,
                        left: 5,
                        bottom: 0,
                      }}
                    >
                      <defs>
                        <linearGradient
                          id="revenueGradient"
                          x1="0"
                          y1="0"
                          x2="0"
                          y2="1"
                        >
                          <stop
                            offset="0%"
                            stopColor="#28634c"
                            stopOpacity={0.25}
                          />
                          <stop
                            offset="100%"
                            stopColor="#28634c"
                            stopOpacity={0.02}
                          />
                        </linearGradient>
                      </defs>

                      <CartesianGrid
                        strokeDasharray="3 3"
                        vertical={false}
                        stroke="#e9eee9"
                      />

                      <XAxis
                        dataKey="day"
                        axisLine={false}
                        tickLine={false}
                        tick={{ fill: "#84918a", fontSize: 12 }}
                        dy={10}
                      />

                      <YAxis
                        axisLine={false}
                        tickLine={false}
                        tickFormatter={(value) => `₹${value / 1000}k`}
                        tick={{ fill: "#84918a", fontSize: 12 }}
                      />

                      <Tooltip
                        formatter={(value) => [
                          formatCurrency(Number(value)),
                          "Revenue",
                        ]}
                        contentStyle={{
                          borderRadius: "10px",
                          border: "1px solid #e9eee9",
                        }}
                      />

                      <Area
                        type="monotone"
                        dataKey="revenue"
                        stroke="#28634c"
                        strokeWidth={3}
                        fill="url(#revenueGradient)"
                        activeDot={{ r: 6 }}
                      />
                    </AreaChart>
                  </ResponsiveContainer>
                </div>
              </div>

              <div className="panel performance-panel">
                <div className="panel-header">
                  <div>
                    <h3>Quick Insights</h3>
                    <p>Business highlights</p>
                  </div>
                </div>

                <div className="insight-item">
                  <div className="insight-icon green">
                    <Coffee size={20} />
                  </div>
                  <div>
                    <strong>Best Selling Product</strong>
                    <p>Cappuccino</p>
                  </div>
                </div>

                <div className="insight-item">
                  <div className="insight-icon orange">
                    <AlertTriangle size={20} />
                  </div>
                  <div>
                    <strong>Inventory Warning</strong>
                    <p>5 products need restocking</p>
                  </div>
                </div>

                <div className="insight-item">
                  <div className="insight-icon blue">
                    <ShoppingBag size={20} />
                  </div>
                  <div>
                    <strong>Total Items Sold</strong>
                    <p>374 items this week</p>
                  </div>
                </div>
              </div>
            </section>

            <section className="panel transactions-panel">
              <div className="panel-header">
                <div>
                  <h3>Recent Transactions</h3>
                  <p>Latest sales from your cafe</p>
                </div>

                <button className="view-all-button">
                  View All
                </button>
              </div>

              <div className="table-wrapper">
                <table>
                  <thead>
                    <tr>
                      <th>Order ID</th>
                      <th>Product</th>
                      <th>Date & Time</th>
                      <th>Amount</th>
                      <th>Status</th>
                    </tr>
                  </thead>

                  <tbody>
                    {transactions.map((transaction) => (
                      <tr key={transaction.id}>
                        <td className="order-id">{transaction.id}</td>
                        <td>{transaction.product}</td>
                        <td>{transaction.date}</td>
                        <td className="amount">
                          {formatCurrency(transaction.amount)}
                        </td>
                        <td>
                          <span
                            className={`status ${
                              transaction.status === "Completed"
                                ? "completed"
                                : "pending"
                            }`}
                          >
                            {transaction.status}
                          </span>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>
          </>
        ) : (
          <section className="panel placeholder-panel">
            <div className="placeholder-icon">
              <Coffee size={30} />
            </div>
            <h2>{activePage}</h2>
            <p>
              This module is planned for the next development milestone.
            </p>
            <button
              className="date-button"
              onClick={() => setActivePage("Overview")}
            >
              Back to Overview
            </button>
          </section>
        )}

        <footer className="footer">
          © 2026 Cafelytics. Sales & Inventory Intelligence.
        </footer>
      </main>
    </div>
  );
}

export default App;