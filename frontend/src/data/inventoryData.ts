export interface InventoryItem {
  id: number;
  name: string;
  category: string;
  quantity: number;
  unit: string;
  reorderLevel: number;
}

export const initialInventory: InventoryItem[] = [
  { id: 1, name: "Coffee Beans", category: "Raw Material", quantity: 12, unit: "kg", reorderLevel: 5 },
  { id: 2, name: "Milk", category: "Dairy", quantity: 8, unit: "litres", reorderLevel: 10 },
  { id: 3, name: "Sugar", category: "Raw Material", quantity: 20, unit: "kg", reorderLevel: 5 },
  { id: 4, name: "Chocolate Syrup", category: "Syrup", quantity: 2, unit: "litres", reorderLevel: 5 },
  { id: 5, name: "Whipped Cream", category: "Dairy", quantity: 0, unit: "kg", reorderLevel: 3 },
  { id: 6, name: "Bread", category: "Bakery", quantity: 15, unit: "packs", reorderLevel: 5 },
  { id: 7, name: "Tea Leaves", category: "Raw Material", quantity: 6, unit: "kg", reorderLevel: 3 },
];