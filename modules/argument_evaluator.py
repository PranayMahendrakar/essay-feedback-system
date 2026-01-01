"""Argument Evaluator - Evaluate argument quality"""
from .base import LlamaClient
class ArgumentEvaluator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You evaluate argument quality and logical reasoning."
    def evaluate_arguments(self, essay: str) -> str:
        return self.client.generate(f"Evaluate the arguments in:\n\n{essay}\n\nAssess: Thesis clarity, Evidence quality, Reasoning, Counterarguments, Persuasiveness.", self.system_prompt)
