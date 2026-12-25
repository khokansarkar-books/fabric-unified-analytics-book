CREATE TABLE dbo.product_embeddings (
    product_id  INT PRIMARY KEY,
    description NVARCHAR(400),
    embedding   VECTOR(1536)          -- size depends on the embedding model
);

DECLARE @q VECTOR(1536) = (SELECT embedding FROM dbo.product_embeddings WHERE product_id = 42);

SELECT TOP 5 product_id, description,
       VECTOR_DISTANCE('cosine', embedding, @q) AS distance
FROM dbo.product_embeddings
WHERE product_id <> 42
ORDER BY distance;
