-- Vector search with tiny vectors
-- Runs in: the sqldb_loyalty SQL database query editor
-- Built in: Lab 11 step 7 of "Mastering Microsoft Fabric and Fabric IQ"
-- Expected order: Semi-skimmed milk 1L, Oat drink 1L, Butter 250g.

CREATE TABLE dbo.product_vectors (
    product_id INT PRIMARY KEY, name NVARCHAR(100), embedding VECTOR(3)
);
INSERT INTO dbo.product_vectors VALUES
    (1, 'Whole milk 1L',        '[0.90, 0.10, 0.00]'),
    (2, 'Semi-skimmed milk 1L', '[0.85, 0.15, 0.00]'),
    (3, 'Oat drink 1L',         '[0.60, 0.30, 0.10]'),
    (4, 'Sourdough loaf',       '[0.00, 0.20, 0.90]'),
    (5, 'Butter 250g',          '[0.70, 0.00, 0.30]');

DECLARE @q VECTOR(3) = (SELECT embedding FROM dbo.product_vectors WHERE product_id = 1);
SELECT TOP 3 name, VECTOR_DISTANCE('cosine', embedding, @q) AS distance
FROM dbo.product_vectors
WHERE product_id <> 1
ORDER BY distance;
