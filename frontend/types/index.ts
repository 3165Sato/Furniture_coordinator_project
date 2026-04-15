export type CoordinateProduct = {
  id: number;
  name: string;
  category: string;
  price: number;
  score: number;
  reason: string;
  url: string;
};

export type CoordinateResponse = {
  summary: string;
  products: CoordinateProduct[];
};
