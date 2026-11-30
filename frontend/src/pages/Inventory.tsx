import { useMemo, useState } from "react";
import { AlertTriangle, Package, Search } from "lucide-react";
import { initialInventory } from "../data/inventoryData";

export default function Inventory() {
  const [search, setSearch] = useState("");

  const filteredInventory = useMemo(
    () =>
      initialInventory.filter((item) =>
        `${item.name} ${item.category}`
          .toLowerCase()
          .includes(search.toLowerCase())
      ),
    [search]
  );

  const lowStockCount = initialInventory.filter(
    (item) => item.quantity <= item.reorderLevel
  ).length;

  return (
    <section className="inventory-page">
      <div className="inventory-heading">
        <div>
          <h1>Inventory Management</h1>
          <p>Monitor stock levels and reorder requirements.</p>
        </div>
      </div>

      <div className="inventory-stats">
        <div className="inventory-stat-card">
          <Package size={22} />
          <div>
            <span>Total Items</span>
            <h2>{initialInventory.length}</h2>
          </div>
        </div>
        <div className="inventory-stat-card">
          <AlertTriangle size={22} />
          <div>
            <span>Low Stock Alerts</span>
            <h2>{lowStockCount}</h2>
          </div>
        </div>
      </div>

      <div className="inventory-panel">
        <div className="inventory-toolbar">
          <div>
            <h3>Stock Records</h3>
            <p>Current cafe inventory levels.</p>
          </div>
          <div className="inventory-search">
            <Search size={17} />
            <input
              value={search}
              onChange={(event) => setSearch(event.target.value)}
              placeholder="Search inventory..."
            />
          </div>
        </div>

        <div className="inventory-table-wrapper">
          <table className="inventory-table">
            <thead>
              <tr>
                <th>Item</th>
                <th>Category</th>
                <th>Quantity</th>
                <th>Reorder Level</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {filteredInventory.map((item) => {
                const lowStock = item.quantity <= item.reorderLevel;
                return (
                  <tr key={item.id}>
                    <td><strong>{item.name}</strong></td>
                    <td>{item.category}</td>
                    <td>{item.quantity} {item.unit}</td>
                    <td>{item.reorderLevel} {item.unit}</td>
                    <td>
                      <span className={`inventory-status ${lowStock ? "low" : "ok"}`}>
                        {lowStock ? "Low Stock" : "In Stock"}
                      </span>
                    </td>
                  </tr>
                );
              })}
              {filteredInventory.length === 0 && (
                <tr>
                  <td colSpan={5} className="inventory-empty">
                    No inventory items found.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}