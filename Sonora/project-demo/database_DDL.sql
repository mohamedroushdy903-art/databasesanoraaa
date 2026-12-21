PRAGMA foreign_keys=ON;
BEGIN;
CREATE TABLE users(
 id INTEGER PRIMARY KEY, name TEXT NOT NULL CHECK(length(trim(name)) BETWEEN 2 AND 60),
 email TEXT NOT NULL UNIQUE COLLATE NOCASE CHECK(email LIKE '_%@_%._%' AND length(email)<=120 AND instr(email,' ')=0),
 password TEXT NOT NULL CHECK(length(password)=97),
 address TEXT NOT NULL DEFAULT '' CHECK(length(address)<=180),
 role TEXT NOT NULL DEFAULT 'customer' CHECK(role IN ('admin','customer'))
) STRICT;
CREATE TABLE suppliers(id INTEGER PRIMARY KEY,name TEXT NOT NULL UNIQUE CHECK(length(trim(name))>1)) STRICT;
CREATE TABLE products(
 id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE COLLATE NOCASE CHECK(length(trim(name)) BETWEEN 2 AND 60),
 category TEXT NOT NULL CHECK(category IN ('Headphones','Speakers','Earbuds')),
 photo INTEGER NOT NULL CHECK(photo BETWEEN 0 AND 8),
 price INTEGER NOT NULL CHECK(price BETWEEN 1 AND 100000000),
 stock INTEGER NOT NULL CHECK(stock BETWEEN 0 AND 1000000),
 threshold INTEGER NOT NULL CHECK(threshold BETWEEN 0 AND 999999),
 supplier INTEGER NOT NULL REFERENCES suppliers
) STRICT;
CREATE TABLE cart(
 customer INTEGER REFERENCES users, product INTEGER REFERENCES products,
 qty INTEGER NOT NULL CHECK(qty BETWEEN 1 AND 99), PRIMARY KEY(customer,product)
) STRICT;
CREATE TABLE promos(
 code TEXT PRIMARY KEY CHECK(length(code) BETWEEN 3 AND 16 AND code NOT GLOB '*[^A-Z0-9]*'),
 percent INTEGER NOT NULL CHECK(percent BETWEEN 1 AND 90),
 active INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1))
) STRICT;
CREATE TABLE orders(
 id INTEGER PRIMARY KEY, customer INTEGER NOT NULL REFERENCES users,
 placed TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 address TEXT NOT NULL CHECK(length(trim(address)) BETWEEN 5 AND 180),
 promo TEXT REFERENCES promos,
 method TEXT NOT NULL CHECK(method IN ('Demo card','Demo wallet')),
 receipt TEXT NOT NULL UNIQUE CHECK(length(receipt)>=8)
) STRICT;
CREATE TABLE lines(
 order_id INTEGER REFERENCES orders, product INTEGER REFERENCES products,
 qty INTEGER NOT NULL CHECK(qty BETWEEN 1 AND 99),
 unit_price INTEGER NOT NULL CHECK(unit_price BETWEEN 1 AND 100000000),
 PRIMARY KEY(order_id,product)
) STRICT;
CREATE TABLE purchases(
 id INTEGER PRIMARY KEY, product INTEGER NOT NULL REFERENCES products,
 supplier INTEGER NOT NULL REFERENCES suppliers,
 qty INTEGER NOT NULL CHECK(qty BETWEEN 1 AND 10000),
 placed TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, received TEXT CHECK(received>=placed)
) STRICT;
CREATE UNIQUE INDEX pending ON purchases(product) WHERE received IS NULL;
CREATE INDEX history ON orders(customer,id);
CREATE TRIGGER cart_add BEFORE INSERT ON cart WHEN NEW.qty>(SELECT stock FROM products WHERE id=NEW.product)
 OR (SELECT role FROM users WHERE id=NEW.customer)<>'customer'
 BEGIN SELECT RAISE(ABORT,'Check customer and available stock'); END;
CREATE TRIGGER cart_edit BEFORE UPDATE ON cart WHEN NEW.qty>(SELECT stock FROM products WHERE id=NEW.product) OR NEW.customer<>OLD.customer
 BEGIN SELECT RAISE(ABORT,'Cart update unavailable'); END;
CREATE TRIGGER valid_order BEFORE INSERT ON orders WHEN
 (SELECT role FROM users WHERE id=NEW.customer)<>'customer' OR
 (NEW.promo IS NOT NULL AND NOT EXISTS(SELECT 1 FROM promos WHERE code=NEW.promo AND active=1))
 BEGIN SELECT RAISE(ABORT,'Invalid customer or inactive promo'); END;
CREATE TRIGGER fixed_rate BEFORE UPDATE OF percent,code ON promos
 BEGIN SELECT RAISE(ABORT,'Create a new code for a different rate'); END;
CREATE TRIGGER sell BEFORE INSERT ON lines BEGIN
 UPDATE products SET stock=stock-NEW.qty WHERE id=NEW.product AND price=NEW.unit_price AND stock>=NEW.qty;
 SELECT CASE WHEN changes()<>1 THEN RAISE(ABORT,'Price or stock changed') END;
END;
CREATE TRIGGER new_purchase BEFORE INSERT ON purchases WHEN NEW.received IS NOT NULL OR
 NOT EXISTS(SELECT 1 FROM products WHERE id=NEW.product AND supplier=NEW.supplier AND stock<=threshold)
 BEGIN SELECT RAISE(ABORT,'Choose a low-stock item and its supplier'); END;
CREATE TRIGGER protect_purchase BEFORE UPDATE ON purchases WHEN OLD.received IS NOT NULL OR NEW.received IS NULL OR NEW.product<>OLD.product OR NEW.qty<>OLD.qty OR NEW.supplier<>OLD.supplier OR NEW.placed<>OLD.placed
 BEGIN SELECT RAISE(ABORT,'Invalid delivery change'); END;
CREATE TRIGGER receive AFTER UPDATE OF received ON purchases BEGIN
 UPDATE products SET stock=stock+NEW.qty WHERE id=NEW.product;
END;
CREATE VIEW totals AS SELECT o.*,sum(l.qty*l.unit_price) gross,
 (sum(l.qty*l.unit_price)*(100-coalesce(p.percent,0))+50)/100 net
 FROM orders o JOIN lines l ON l.order_id=o.id LEFT JOIN promos p ON p.code=o.promo GROUP BY o.id;
COMMIT;
CREATE TRIGGER lock_orders_UPDATE BEFORE UPDATE ON orders BEGIN SELECT RAISE(ABORT,'Sales are permanent'); END;
CREATE TRIGGER lock_orders_DELETE BEFORE DELETE ON orders BEGIN SELECT RAISE(ABORT,'Sales are permanent'); END;
CREATE TRIGGER lock_lines_UPDATE BEFORE UPDATE ON lines BEGIN SELECT RAISE(ABORT,'Sales are permanent'); END;
CREATE TRIGGER lock_lines_DELETE BEFORE DELETE ON lines BEGIN SELECT RAISE(ABORT,'Sales are permanent'); END;
