# Outline of an evaluation run with the data agent SDK
import pandas as pd
from fabric.dataagent.evaluation import evaluate_data_agent

questions = pd.DataFrame({
    "question": ["What were net sales in the North region last week?",
                 "Which freezers breached overnight?"],
    "expected_answer": ["...", "..."],     # filled in by a person who checked the data
})

results = evaluate_data_agent(questions, "Ask Harborline", workspace_name="Harborline-Dev")
