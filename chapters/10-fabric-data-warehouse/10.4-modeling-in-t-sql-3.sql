CREATE FUNCTION fin.margin_pct (@net DECIMAL(12, 2), @cost DECIMAL(12, 2))
RETURNS DECIMAL(6, 2)
AS
BEGIN
    RETURN CASE WHEN @net = 0 THEN NULL ELSE 100.0 * (@net - @cost) / @net END;
END;
