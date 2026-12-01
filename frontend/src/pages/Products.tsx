import { useMemo, useState } from "react";
import { Plus, Search, Package, IndianRupee, X } from "lucide-react";
import { initialProducts, type Product } from "../data/productsData";

export default function Products() {
  const [products, setProducts] = useState<Product[]>(initialProducts);
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("All");
  const [showModal, setShowModal] = useState(false);

  const [name, setName] = useState("");
  const [newCategory, setNewCategory] = useState("Coffee");
  const [price, setPrice] = useState("");

  const filteredProducts = useMemo(() => {
    return products.filter((product) => {
      const matchesSearch = product.name.toLowerCase().includes(search.toLowerCase());
      const matchesCategory = category === "All" || product.category === category;
      return matchesSearch && matchesCategory;
    });
  }, [products, search, category]);

  const availableCount = products.filter(p => p.status === "Available").length;
  const averagePrice = products.length
    ? products.reduce((sum, p) => sum + p.price, 0) / products.length
    : 0;

  const addProduct = () => {
    if (!name.trim() || !price || Number(price) <= 0) {
      alert("Please enter a valid product name and price.");
      return;
    }

    const newProduct: Product = {
      id: Date.now(),
      name: name.trim(),
      category: newCategory,
      price: Number(price),
      status: "Available",
    };

    setProducts(prev => [newProduct, ...prev]);
    setName("");
    setPrice("");
    setNewCategory("Coffee");
    setShowModal(false);
  };

  const toggleStatus = (id: number) => {
    setProducts(prev =>
      prev.map(product =>
        product.id === id
          ? {
              ...product,
              status: product.status === "Available" ? "Unavailable" : "Available",
            }
          : product
      )
    );
  };

  return (
    <div className="products-page">
      <div className="page-heading">
        <div>
          <h1>Products & Menu</h1>
          <p>Manage your cafe products, categories and pricing.</p>
        </div>

        <button className="primary-btn" onClick={() => setShowModal(true)}>
          <Plus size={18} /> Add Product
        </button>
      </div>

      <div className="product-stats">
        <div className="product-stat-card">
          <Package />
          <div><span>Total Products</span><h2>{products.length}</h2></div>
        </div>
        <div className="product-stat-card">
          <div className="available-dot" />
          <div><span>Available Products</span><h2>{availableCount}</h2></div>
        </div>
        <div className="product-stat-card">
          <IndianRupee />
          <div><span>Average Price</span><h2>₹{averagePrice.toFixed(0)}</h2></div>
        </div>
      </div>

      <div className="products-panel">
        <div className="products-toolbar">
          <div className="search-box">
            <Search size={18} />
            <input
              placeholder="Search products..."
              value={search}
              onChange={e => setSearch(e.target.value)}
            />
          </div>

          <select value={category} onChange={e => setCategory(e.target.value)}>
            <option value="All">All Categories</option>
            <option value="Coffee">Coffee</option>
            <option value="Dessert">Dessert</option>
            <option value="Snacks">Snacks</option>
            <option value="Beverages">Beverages</option>
          </select>
        </div>

        <div className="table-container">
          <table className="products-table">
            <thead>
              <tr>
                <th>Product Name</th>
                <th>Category</th>
                <th>Price</th>
                <th>Status</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {filteredProducts.map(product => (
                <tr key={product.id}>
                  <td><strong>{product.name}</strong></td>
                  <td>{product.category}</td>
                  <td>₹{product.price}</td>
                  <td>
                    <span className={`product-status ${product.status.toLowerCase()}`}>
                      {product.status}
                    </span>
                  </td>
                  <td>
                    <button
                      className="text-action"
                      onClick={() => toggleStatus(product.id)}
                    >
                      {product.status === "Available" ? "Mark Unavailable" : "Mark Available"}
                    </button>
                  </td>
                </tr>
              ))}
              {filteredProducts.length === 0 && (
                <tr><td colSpan={5} className="empty-row">No products found.</td></tr>
              )}
            </tbody>
          </table>
        </div>
      </div>

      {showModal && (
        <div className="modal-overlay">
          <div className="product-modal">
            <div className="modal-heading">
              <h2>Add New Product</h2>
              <button className="close-btn" onClick={() => setShowModal(false)}>
                <X size={20} />
              </button>
            </div>

            <label>Product Name</label>
            <input
              value={name}
              onChange={e => setName(e.target.value)}
              placeholder="e.g. Espresso"
            />

            <label>Category</label>
            <select value={newCategory} onChange={e => setNewCategory(e.target.value)}>
              <option>Coffee</option>
              <option>Dessert</option>
              <option>Snacks</option>
              <option>Beverages</option>
            </select>

            <label>Price (₹)</label>
            <input
              type="number"
              min="1"
              value={price}
              onChange={e => setPrice(e.target.value)}
              placeholder="Enter price"
            />

            <button className="primary-btn modal-submit" onClick={addProduct}>
              Add Product
            </button>
          </div>
        </div>
      )}
    </div>
  );
}