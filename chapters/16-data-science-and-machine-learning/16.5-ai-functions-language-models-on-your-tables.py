import pandas as pd
import synapse.ml.aifunc as aifunc   # enables the .ai accessor

comments = pd.DataFrame({"comment": [
    "Bread was stale again this morning",
    "Queue at checkout was far too long",
    "Love the new oat milk, please keep it",
]})

comments["topic"] = comments["comment"].ai.classify("freshness", "queues", "range", "price", "other")
comments["sentiment"] = comments["comment"].ai.analyze_sentiment()
display(comments)
