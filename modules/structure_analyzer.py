"""Structure Analyzer - Analyze essay structure"""
from .base import LlamaClient
class StructureAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You analyze essay structure and organization as an expert writing tutor."
    def analyze_structure(self, essay: str) -> str:
        return self.client.generate(f"Analyze the structure of this essay:\n\n{essay}\n\nEvaluate: Introduction, Body paragraphs, Transitions, Conclusion, Overall organization.", self.system_prompt)
