"""Improvement Suggester - Suggest specific improvements"""
from .base import LlamaClient
class ImprovementSuggester:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You provide constructive, specific improvement suggestions."
    def suggest_improvements(self, essay: str) -> str:
        return self.client.generate(f"Suggest improvements for:\n\n{essay}\n\nProvide: Specific suggestions, Examples, Priority order.", self.system_prompt)
