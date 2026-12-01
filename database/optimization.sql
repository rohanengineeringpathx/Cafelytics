USE cafelytics_db;

-- Faster sales filtering by branch and date
CREATE INDEX idx_sales_branch_date
ON sales(branch_id, sale_date);

-- Faster product category filtering
CREATE INDEX idx_products_category
ON products(category_id);

-- Faster sale item lookup by product
CREATE INDEX idx_sale_items_product
ON sale_items(product_id);

-- Faster inventory lookup by branch
CREATE INDEX idx_inventory_branch
ON inventory_items(branch_id);

USE cafelytics_db;

-- 1. Overall Dashboard Summary
CREATE OR REPLACE VIEW vw_dashboard_summary AS
SELECT
    COUNT(*) AS total_orders,
    COALESCE(SUM(total_amount), 0) AS total_revenue,
    COALESCE(AVG(total_amount), 0) AS average_order_value
FROM sales;

-- 2. Best Selling Products
CREATE OR REPLACE VIEW vw_best_selling_products AS
SELECT
    p.product_name,
    SUM(si.quantity) AS total_quantity_sold,
    SUM(si.subtotal) AS total_revenue
FROM sale_items si
JOIN products p ON si.product_id = p.product_id
GROUP BY p.product_id, p.product_name;

-- 3. Low Stock Inventory
CREATE OR REPLACE VIEW vw_low_stock_items AS
SELECT
    item_name,
    current_stock,
    reorder_level,
    unit
FROM inventory_items
WHERE current_stock <= reorder_level;

SELECT * FROM vw_dashboard_summary;

SELECT * FROM vw_best_selling_products
ORDER BY total_quantity_sold DESC;

SELECT * FROM vw_low_stock_items;