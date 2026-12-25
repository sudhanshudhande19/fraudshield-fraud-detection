USE fraudshield;

DROP TABLE IF EXISTS transactions;

CREATE TABLE transactions (
    trans_time DATETIME,
    cc_num     VARCHAR(25),
    merchant   VARCHAR(100),
    category   VARCHAR(50),
    amt        DECIMAL(10,2),
    state      VARCHAR(5),
    lat        DOUBLE,
    lon        DOUBLE,
    dob        DATE,
    merch_lat  DOUBLE,
    merch_lon  DOUBLE,
    is_fraud   INT
);
