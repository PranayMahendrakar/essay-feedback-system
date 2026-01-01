"""Rubric Scorer - Score against a rubric"""
from .base import LlamaClient
class RubricScorer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You score essays against academic rubrics."
    def score_essay(self, essay: str, rubric: str = "standard") -> str:
        return self.client.generate(f"Score this essay using a {rubric} rubric:\n\n{essay}\n\nProvide: Category scores (1-5), Justifications, Overall grade.", self.system_prompt)
