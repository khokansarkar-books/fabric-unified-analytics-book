ALTER TABLE sales.transactions
ADD CONSTRAINT positive_quantity CHECK (quantity > 0);
