"""Evidence Analyzer - Analyze use of evidence"""
from .base import LlamaClient
class EvidenceAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You analyze the use and quality of evidence in essays."
    def analyze_evidence(self, essay: str) -> str:
        return self.client.generate(f"Analyze evidence usage in:\n\n{essay}\n\nEvaluate: Source quality, Integration, Analysis, Citation needs.", self.system_prompt)
