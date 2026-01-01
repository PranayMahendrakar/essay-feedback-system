"""Clarity Checker - Check writing clarity"""
from .base import LlamaClient
class ClarityChecker:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You assess writing clarity and readability."
    def check_clarity(self, essay: str) -> str:
        return self.client.generate(f"Check clarity of:\n\n{essay}\n\nIdentify: Unclear sentences, Jargon, Ambiguity, Readability issues.", self.system_prompt)
