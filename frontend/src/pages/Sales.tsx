import { useMemo, useState } from "react";
import {
  Search,
  Plus,
  ShoppingCart,
  IndianRupee,
  Receipt,
  X,
} from "lucide-react";

import { initialSales, type Sale } from "../data/salesData";

export default function Sales() {
  const [sales, setSales] = useState<Sale[]>(initialSales);
  const [search, setSearch] = useState("");
  const [filter, setFilter] = useState("All");
  const [showForm, setShowForm] = useState(false);

  const [product, setProduct] = useState("");
  const [quantity, setQuantity] = useState(1);
  const [amount, setAmount] = useState("");
  const [payment, setPayment] = useState<"Paid" | "Pending">("Paid");

  const filteredSales = useMemo(() => {
    return sales.filter((sale) => {
      const matchesSearch =
        sale.id.toLowerCase().includes(search.toLowerCase()) ||
        sale.product.toLowerCase().includes(search.toLowerCase());

      const matchesFilter =
        filter === "All" || sale.payment === filter;

      return matchesSearch && matchesFilter;
    });
  }, [sales, search, filter]);

  const totalRevenue = sales.reduce(
    (total, sale) => total + sale.amount,
    0
  );

  const totalOrders = sales.length;

  const averageOrder = totalOrders
    ? totalRevenue / totalOrders
    : 0;

  const addSale = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();

    const newSale: Sale = {
      id: `ORD-${1025 + sales.length - 5}`,
      product,
      quantity,
      amount: Number(amount),
      date: new Date().toISOString().slice(0, 10),
      payment,
    };

    setSales((previous) => [newSale, ...previous]);
    setProduct("");
    setQuantity(1);
    setAmount("");
    setPayment("Paid");
    setShowForm(false);
  };

  return (
    <section className="sales-page">
      <div className="sales-heading">
        <div>
          <h1>Sales Management</h1>
          <p>Track, manage and review your cafe sales.</p>
        </div>

        <button
          className="sales-primary-button"
          onClick={() => setShowForm(true)}
        >
          <Plus size={18} /> Add New Sale
        </button>
      </div>

      <div className="sales-stats">
        <div className="sales-stat-card">
          <span>Total Sales</span>
          <h2>₹{totalRevenue.toLocaleString("en-IN")}</h2>
          <IndianRupee size={20} />
        </div>

        <div className="sales-stat-card">
          <span>Total Orders</span>
          <h2>{totalOrders}</h2>
          <ShoppingCart size={20} />
        </div>

        <div className="sales-stat-card">
          <span>Average Order Value</span>
          <h2>₹{averageOrder.toFixed(0)}</h2>
          <Receipt size={20} />
        </div>
      </div>

      <div className="sales-table-panel">
        <div className="sales-toolbar">
          <div>
            <h3>Sales Records</h3>
            <p>View and manage recent transactions.</p>
          </div>

          <div className="sales-controls">
            <div className="sales-search">
              <Search size={17} />
              <input
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search sales..."
              />
            </div>

            <select
              value={filter}
              onChange={(e) => setFilter(e.target.value)}
            >
              <option value="All">All Payments</option>
              <option value="Paid">Paid</option>
              <option value="Pending">Pending</option>
            </select>
          </div>
        </div>

        <div className="sales-table-wrapper">
          <table className="sales-table">
            <thead>
              <tr>
                <th>Order ID</th>
                <th>Product</th>
                <th>Quantity</th>
                <th>Date</th>
                <th>Amount</th>
                <th>Payment</th>
              </tr>
            </thead>

            <tbody>
              {filteredSales.map((sale) => (
                <tr key={sale.id}>
                  <td><strong>{sale.id}</strong></td>
                  <td>{sale.product}</td>
                  <td>{sale.quantity}</td>
                  <td>{sale.date}</td>
                  <td>₹{sale.amount.toLocaleString("en-IN")}</td>
                  <td>
                    <span className={`sale-payment ${sale.payment.toLowerCase()}`}>
                      {sale.payment}
                    </span>
                  </td>
                </tr>
              ))}

              {filteredSales.length === 0 && (
                <tr>
                  <td colSpan={6} className="sales-empty">
                    No sales records found.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>

      {showForm && (
        <div className="sales-modal-overlay">
          <form className="sales-modal" onSubmit={addSale}>
            <div className="sales-modal-header">
              <h3>Add New Sale</h3>
              <button
                type="button"
                onClick={() => setShowForm(false)}
                aria-label="Close form"
              >
                <X size={20} />
              </button>
            </div>

            <label>Product Name</label>
            <input
              required
              value={product}
              onChange={(e) => setProduct(e.target.value)}
              placeholder="e.g. Cappuccino"
            />

            <label>Quantity</label>
            <input
              required
              type="number"
              min="1"
              value={quantity}
              onChange={(e) => setQuantity(Number(e.target.value))}
            />

            <label>Total Amount (₹)</label>
            <input
              required
              type="number"
              min="1"
              value={amount}
              onChange={(e) => setAmount(e.target.value)}
              placeholder="Enter amount"
            />

            <label>Payment Status</label>
            <select
              value={payment}
              onChange={(e) =>
                setPayment(e.target.value as "Paid" | "Pending")
              }
            >
              <option value="Paid">Paid</option>
              <option value="Pending">Pending</option>
            </select>

            <button className="sales-primary-button" type="submit">
              Save Sale
            </button>
          </form>
        </div>
      )}
    </section>
  );
}