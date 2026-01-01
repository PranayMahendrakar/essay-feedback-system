"""Style Advisor - Advise on writing style"""
from .base import LlamaClient
class StyleAdvisor:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You advise on academic writing style and tone."
    def advise_style(self, essay: str, style_guide: str = "academic") -> str:
        return self.client.generate(f"Advise on style ({style_guide}) for:\n\n{essay}\n\nAddress: Tone, Voice, Word choice, Formality.", self.system_prompt)
