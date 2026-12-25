# nb_agent_evaluation
# Runs in: a PySpark notebook in Harborline-Dev
# Built in: Section 17.5 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.
# An outline: fill in expected_answer with answers a person has checked.

# %% Evaluate the data agent
# Outline of an evaluation run with the data agent SDK
import pandas as pd
from fabric.dataagent.evaluation import evaluate_data_agent

questions = pd.DataFrame({
    "question": ["What were net sales in the North region last week?",
                 "Which freezers breached overnight?"],
    "expected_answer": ["...", "..."],     # filled in by a person who checked the data
})

results = evaluate_data_agent(questions, "Ask Harborline", workspace_name="Harborline-Dev")
