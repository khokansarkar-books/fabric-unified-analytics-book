# nb_freezer_simulator
# Runs in: a Python notebook
# Built in: Labs 12 and 13 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.
# Sends 4,800 readings (120 stores x 2 freezers x 20). Store 37, freezer 1 warms up.
# Includes the freezer_key field added in Lab 13 step 7.

# %% Install the Event Hubs client (run first)
%pip install azure-eventhub

# %% Send the readings
import datetime
import json
import random
from azure.eventhub import EventData, EventHubProducerClient

conn = "<paste the connection string here>"
producer = EventHubProducerClient.from_connection_string(conn)

random.seed(37)
start = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(minutes=10)
batch, sent = producer.create_batch(), 0

for step in range(20):                          # 20 readings, 30 seconds apart
    ts = (start + datetime.timedelta(seconds=30 * step)).isoformat()
    for store in range(1, 121):
        for freezer in (1, 2):
            temp = round(random.uniform(-20.5, -18.0), 2)
            if store == 37 and freezer == 1:    # door left ajar
                temp = round(-19.0 + step * 0.6, 2)
            event = EventData(json.dumps({
                "freezer_key": f"{store}-{freezer}",
                "store_id": store, "freezer_id": freezer, "temp_c": temp, "ts": ts,
            }))
            try:
                batch.add(event)
            except ValueError:                  # batch full: send it, start another
                producer.send_batch(batch)
                sent += len(batch)
                batch = producer.create_batch()
                batch.add(event)

producer.send_batch(batch)
sent += len(batch)
producer.close()
print(f"sent {sent} readings")
