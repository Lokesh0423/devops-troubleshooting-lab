CREATE TABLE IF NOT EXISTS orders (
  order_ref text PRIMARY KEY,
  quantity integer NOT NULL CHECK (quantity > 0)
);
INSERT INTO orders (order_ref, quantity) VALUES ('LAB-001', 2)
ON CONFLICT (order_ref) DO NOTHING;
