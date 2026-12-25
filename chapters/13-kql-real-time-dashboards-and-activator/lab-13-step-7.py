event = EventData(json.dumps({
    "freezer_key": f"{store}-{freezer}",
    "store_id": store, "freezer_id": freezer, "temp_c": temp, "ts": ts,
}))
