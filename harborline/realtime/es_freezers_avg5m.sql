-- SQL operator in the es_freezers eventstream (section 12.2)
-- Five-minute average per freezer, emitted at the end of each window
SELECT store_id, freezer_id,
       AVG(temp_c) AS avg_temp_c,
       MAX(temp_c) AS max_temp_c,
       System.Timestamp() AS window_end
FROM FreezerInput TIMESTAMP BY ts
GROUP BY store_id, freezer_id, TumblingWindow(minute, 5)
