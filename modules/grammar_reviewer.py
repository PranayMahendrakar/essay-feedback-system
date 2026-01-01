"""Grammar Reviewer - Review grammar and mechanics"""
from .base import LlamaClient
class GrammarReviewer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You review grammar, punctuation, and writing mechanics."
    def review_grammar(self, essay: str) -> str:
        return self.client.generate(f"Review grammar in:\n\n{essay}\n\nIdentify: Grammar errors, Punctuation issues, Spelling, Style inconsistencies.", self.system_prompt)
