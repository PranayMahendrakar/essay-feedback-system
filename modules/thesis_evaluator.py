"""Thesis Evaluator - Evaluate thesis statement"""
from .base import LlamaClient
class ThesisEvaluator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You evaluate thesis statements for academic essays."
    def evaluate_thesis(self, essay: str) -> str:
        return self.client.generate(f"Evaluate the thesis in:\n\n{essay}\n\nAssess: Clarity, Specificity, Arguability, Position, Support.", self.system_prompt)
