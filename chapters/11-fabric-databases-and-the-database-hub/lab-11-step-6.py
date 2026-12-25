spark.sql("""
    SELECT s.region, COUNT(*) AS orders, ROUND(SUM(o.amount), 2) AS revenue
    FROM app_orders o JOIN stores s ON s.store_id = o.store_id
    GROUP BY s.region ORDER BY revenue DESC
""").show()
