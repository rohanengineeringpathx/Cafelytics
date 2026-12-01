USE cafelytics_db;

DELIMITER //

-- 1. Get sales summary for a branch
CREATE PROCEDURE sp_branch_sales_summary(
    IN p_branch_id INT
)
BEGIN
    SELECT
        branch_id,
        COUNT(*) AS total_orders,
        COALESCE(SUM(total_amount), 0) AS total_revenue,
        COALESCE(AVG(total_amount), 0) AS average_order_value
    FROM sales
    WHERE branch_id = p_branch_id
    GROUP BY branch_id;
END //

-- 2. Get low stock items for a branch
CREATE PROCEDURE sp_get_low_stock_items(
    IN p_branch_id INT
)
BEGIN
    SELECT
        inventory_id,
        item_name,
        current_stock,
        reorder_level,
        unit
    FROM inventory_items
    WHERE branch_id = p_branch_id
      AND current_stock <= reorder_level
    ORDER BY current_stock ASC;
END //

DELIMITER ;