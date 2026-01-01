"""Feedback Generator - Generate comprehensive feedback"""
from .base import LlamaClient
class FeedbackGenerator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You generate encouraging, constructive feedback for student writers."
    def generate_feedback(self, essay: str, focus_areas: str = "") -> str:
        return self.client.generate(f"Generate constructive feedback for:\n\n{essay}\n\nFocus on: {focus_areas if focus_areas else 'all aspects'}\n\nBe encouraging and specific.", self.system_prompt)
