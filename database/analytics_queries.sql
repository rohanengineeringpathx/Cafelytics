SELECT SUM(total_amount) AS total_revenue
FROM sales;

SELECT
    p.product_name,
    SUM(si.quantity) AS total_sold,
    SUM(si.subtotal) AS total_sales
FROM sale_items si
JOIN products p ON si.product_id = p.product_id
GROUP BY p.product_id, p.product_name
ORDER BY total_sold DESC;

SELECT
    DATE(sale_date) AS sale_day,
    COUNT(*) AS total_orders,
    SUM(total_amount) AS daily_revenue
FROM sales
GROUP BY DATE(sale_date)
ORDER BY sale_day DESC;

SELECT
    item_name,
    current_stock,
    reorder_level,
    'LOW STOCK' AS status
FROM inventory_items
WHERE current_stock <= reorder_level;

SELECT
    p.product_name,
    i.item_name,
    ri.quantity_required,
    i.unit
FROM recipes r
JOIN products p ON r.product_id = p.product_id
JOIN recipe_ingredients ri ON r.recipe_id = ri.recipe_id
JOIN inventory_items i ON ri.inventory_id = i.inventory_id;