CREATE TABLE products (
  id INTEGER PRIMARY KEY,
  name TEXT,
  sku TEXT UNIQUE,
  price DECIMAL,
  company_id INTEGER,
  low_stock_threshold INTEGER
);

CREATE TABLE warehouses (
  id INTEGER PRIMARY KEY,
  name TEXT,
  company_id INTEGER
);

CREATE TABLE inventory (
  id INTEGER PRIMARY KEY,
  product_id INTEGER,
  warehouse_id INTEGER,
  quantity INTEGER
);

CREATE TABLE suppliers (
  id INTEGER PRIMARY KEY,
  name TEXT,
  contact_email TEXT
);