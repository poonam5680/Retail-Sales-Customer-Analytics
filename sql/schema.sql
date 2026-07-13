create table customers(
	customer_id varchar(20) primary key,
	customer_name varchar(50) not null,
	segment varchar(50) not null,
	
	constraint chk_segment
	CHECK(segment IN('Consumer','Corporate','Home Office'))	
);

CREATE TABLE products (
    product_id VARCHAR(30) PRIMARY KEY,
    category VARCHAR(50) NOT NULL,
    sub_category VARCHAR(50) NOT NULL,
    product_name VARCHAR(255) NOT NULL
);

CREATE TABLE locations (
    location_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,     -- location id is not present into dataset

    country VARCHAR(50) NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(100) NOT NULL,
    postal_code VARCHAR(20),
    region VARCHAR(30) NOT NULL,

    CONSTRAINT chk_region
    CHECK (region IN ('East', 'West', 'Central', 'South'))
);


CREATE TABLE orders (

    order_id VARCHAR(30) PRIMARY KEY,

    customer_id VARCHAR(20) NOT NULL,

    location_id INT NOT NULL,

    order_date DATE NOT NULL,

    ship_date DATE NOT NULL,

    ship_mode VARCHAR(30) NOT NULL,

    CONSTRAINT fk_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    CONSTRAINT fk_location
        FOREIGN KEY (location_id)
        REFERENCES locations(location_id),

    CONSTRAINT chk_ship_date
        CHECK (ship_date >= order_date),

    CONSTRAINT chk_ship_mode
        CHECK (
            ship_mode IN (
                'First Class',
                'Second Class',
                'Standard Class',
                'Same Day'
            )
        )
);

CREATE TABLE sales (

    sales_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    order_id VARCHAR(30) NOT NULL,

    product_id VARCHAR(30) NOT NULL,

    sales NUMERIC(10,2) NOT NULL,

    quantity INT NOT NULL,

    discount NUMERIC(4,2) NOT NULL,

    profit NUMERIC(10,2) NOT NULL,

    CONSTRAINT fk_order
        FOREIGN KEY (order_id)
        REFERENCES orders(order_id),

    CONSTRAINT fk_product
        FOREIGN KEY (product_id)
        REFERENCES products(product_id),

    CONSTRAINT chk_sales
        CHECK (sales >= 0),

    CONSTRAINT chk_quantity
        CHECK (quantity > 0),

    CONSTRAINT chk_discount
        CHECK (discount BETWEEN 0 AND 1)
);

-- Add Unique Constraints(Can do it directly while creating table)

ALTER TABLE locations
ADD CONSTRAINT uq_location
UNIQUE (country, city, state, postal_code, region);

-- ADD Indexes(Indexes speed up searches and joins)
CREATE INDEX idx_orders_customer
ON orders(customer_id);

CREATE INDEX idx_orders_location
ON orders(location_id);

CREATE INDEX idx_sales_order
ON sales(order_id);

CREATE INDEX idx_sales_product
ON sales(product_id);