from sqlalchemy import (
    Column, Integer, String, Boolean, DateTime,
    Date, Numeric, ForeignKey, Enum, Index,
    TIMESTAMP, text
)
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Branch(Base):
    __tablename__ = "branches"

    branch_id = Column(Integer, primary_key=True, autoincrement=True)
    branch_name = Column(String(100), nullable=False)
    address = Column(String(255))
    created_at = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, autoincrement=True)
    branch_id = Column(Integer, ForeignKey("branches.branch_id"))
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(
        Enum("admin", "manager", "staff", name="user_role"),
        server_default=text("'staff'")
    )
    created_at = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))


class Category(Base):
    __tablename__ = "categories"

    category_id = Column(Integer, primary_key=True, autoincrement=True)
    category_name = Column(String(100), nullable=False, unique=True)


class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True, autoincrement=True)
    category_id = Column(Integer, ForeignKey("categories.category_id"))
    product_name = Column(String(150), nullable=False)
    selling_price = Column(Numeric(10, 2), nullable=False)
    is_active = Column(Boolean, server_default=text("TRUE"))
    created_at = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))


class Sale(Base):
    __tablename__ = "sales"
    __table_args__ = (
        Index("idx_sale_date", "sale_date"),
    )

    sale_id = Column(Integer, primary_key=True, autoincrement=True)
    branch_id = Column(Integer, ForeignKey("branches.branch_id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    sale_date = Column(DateTime, server_default=text("CURRENT_TIMESTAMP"))
    total_amount = Column(Numeric(10, 2), nullable=False)
    payment_method = Column(
        Enum("cash", "card", "upi", name="payment_method"),
        server_default=text("'cash'")
    )


class SaleItem(Base):
    __tablename__ = "sale_items"

    sale_item_id = Column(Integer, primary_key=True, autoincrement=True)
    sale_id = Column(Integer, ForeignKey("sales.sale_id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.product_id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10, 2), nullable=False)
    subtotal = Column(Numeric(10, 2), nullable=False)


class InventoryItem(Base):
    __tablename__ = "inventory_items"

    inventory_id = Column(Integer, primary_key=True, autoincrement=True)
    branch_id = Column(Integer, ForeignKey("branches.branch_id"), nullable=False)
    item_name = Column(String(150), nullable=False)
    unit = Column(String(30), nullable=False)
    current_stock = Column(Numeric(10, 2), server_default=text("0"))
    reorder_level = Column(Numeric(10, 2), server_default=text("0"))


class Recipe(Base):
    __tablename__ = "recipes"

    recipe_id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(
        Integer, ForeignKey("products.product_id"),
        nullable=False, unique=True
    )


class RecipeIngredient(Base):
    __tablename__ = "recipe_ingredients"

    recipe_ingredient_id = Column(Integer, primary_key=True, autoincrement=True)
    recipe_id = Column(Integer, ForeignKey("recipes.recipe_id"), nullable=False)
    inventory_id = Column(
        Integer, ForeignKey("inventory_items.inventory_id"), nullable=False
    )
    quantity_required = Column(Numeric(10, 2), nullable=False)


class StockMovement(Base):
    __tablename__ = "stock_movements"

    movement_id = Column(Integer, primary_key=True, autoincrement=True)
    inventory_id = Column(
        Integer, ForeignKey("inventory_items.inventory_id"), nullable=False
    )
    user_id = Column(Integer, ForeignKey("users.user_id"))
    movement_type = Column(
        Enum("IN", "OUT", "ADJUSTMENT", name="movement_type"),
        nullable=False
    )
    quantity = Column(Numeric(10, 2), nullable=False)
    movement_date = Column(DateTime, server_default=text("CURRENT_TIMESTAMP"))
    notes = Column(String(255))