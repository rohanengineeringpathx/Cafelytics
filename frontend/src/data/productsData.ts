export interface Product {
  id: number;
  name: string;
  category: string;
  price: number;
  status: "Available" | "Unavailable";
}

export const initialProducts: Product[] = [
  { id: 1, name: "Cappuccino", category: "Coffee", price: 120, status: "Available" },
  { id: 2, name: "Cold Coffee", category: "Coffee", price: 140, status: "Available" },
  { id: 3, name: "Latte", category: "Coffee", price: 130, status: "Available" },
  { id: 4, name: "Chocolate Brownie", category: "Dessert", price: 90, status: "Available" },
  { id: 5, name: "Veg Sandwich", category: "Snacks", price: 100, status: "Unavailable" },
  { id: 6, name: "Iced Tea", category: "Beverages", price: 80, status: "Available" },
];