CREATE TABLE DIM_LOCATION (
    location_id INT AUTOINCREMENT,
    city STRING,
    state STRING,
    zip_code STRING
);

CREATE TABLE DIM_PROPERTY (
    property_id INT AUTOINCREMENT,
    bed INT,
    bath FLOAT,
    house_size FLOAT
);

CREATE TABLE FACT_PROPERTY (
    brokered_by STRING,
    status STRING,
    price FLOAT,
    bed INT,
    bath FLOAT,
    acre_lot FLOAT,
    street STRING,
    city STRING,
    state STRING,
    zip_code STRING,
    house_size FLOAT,
    prev_sold_date DATE
);