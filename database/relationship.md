# Cafelytics Database Relationships

## Database Name
`cafelytics_db`

## 1. Branches and Users
- Relationship: One-to-Many (1:N)
- One branch can have multiple users.
- Foreign Key: `users.branch_id`

## 2. Categories and Products
- Relationship: One-to-Many (1:N)
- One category can contain multiple products.
- Foreign Key: `products.category_id`

## 3. Branches and Sales
- Relationship: One-to-Many (1:N)
- One branch can generate multiple sales.
- Foreign Key: `sales.branch_id`

## 4. Users and Sales
- Relationship: One-to-Many (1:N)
- One user can record multiple sales.
- Foreign Key: `sales.user_id`

## 5. Sales and Sale Items
- Relationship: One-to-Many (1:N)
- One sale can contain multiple sale items.
- Foreign Key: `sale_items.sale_id`

## 6. Products and Sale Items
- Relationship: One-to-Many (1:N)
- One product can appear in multiple sale items.
- Foreign Key: `sale_items.product_id`

## 7. Branches and Inventory Items
- Relationship: One-to-Many (1:N)
- One branch can maintain multiple inventory items.
- Foreign Key: `inventory_items.branch_id`

## 8. Products and Recipes
- Relationship: One-to-One (1:1)
- Each product can have one recipe.
- Foreign Key: `recipes.product_id` (UNIQUE)

## 9. Recipes and Recipe Ingredients
- Relationship: One-to-Many (1:N)
- One recipe can contain multiple ingredients.
- Foreign Key: `recipe_ingredients.recipe_id`

## 10. Inventory Items and Recipe Ingredients
- Relationship: One-to-Many (1:N)
- One inventory item can be used in multiple recipes.
- Foreign Key: `recipe_ingredients.inventory_id`

## 11. Inventory Items and Stock Movements
- Relationship: One-to-Many (1:N)
- One inventory item can have multiple stock movement records.
- Foreign Key: `stock_movements.inventory_id`

## 12. Users and Stock Movements
- Relationship: One-to-Many (1:N)
- One user can record multiple stock movements.
- Foreign Key: `stock_movements.user_id`

## Conclusion
The Cafelytics database uses relational tables connected through primary and foreign keys. These relationships support sales tracking, product management, inventory monitoring, and recipe-based ingredient planning.