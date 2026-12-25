# nb_ai_functions
# Runs in: a Python or PySpark notebook (AI functions enabled)
# Built in: Section 16.5 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.

# %% Classify and score customer comments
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
