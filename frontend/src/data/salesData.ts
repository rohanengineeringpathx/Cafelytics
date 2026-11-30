export interface Sale {
  id: string;
  product: string;
  quantity: number;
  amount: number;
  date: string;
  payment: "Paid" | "Pending";
}

export const initialSales: Sale[] = [
  {
    id: "ORD-1024",
    product: "Cappuccino",
    quantity: 2,
    amount: 360,
    date: "2026-11-30",
    payment: "Paid",
  },
  {
    id: "ORD-1023",
    product: "Cold Coffee",
    quantity: 1,
    amount: 140,
    date: "2026-11-30",
    payment: "Paid",
  },
  {
    id: "ORD-1022",
    product: "Chocolate Brownie",
    quantity: 2,
    amount: 180,
    date: "2026-11-29",
    payment: "Pending",
  },
  {
    id: "ORD-1021",
    product: "Latte",
    quantity: 1,
    amount: 130,
    date: "2026-11-29",
    payment: "Paid",
  },
  {
    id: "ORD-1020",
    product: "Espresso",
    quantity: 2,
    amount: 200,
    date: "2026-11-28",
    payment: "Paid",
  },
];