#!/usr/bin/env python3
"""Essay Feedback System - Author: Pranay M"""
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.markdown import Markdown
from modules import *

console = Console()

def main():
    console.print(Panel("✍️ ESSAY FEEDBACK SYSTEM ✍️\nConstructive Writing Feedback", style="bold magenta"))
    
    mods = [("Analyze Structure", StructureAnalyzer()), ("Evaluate Arguments", ArgumentEvaluator()),
            ("Check Clarity", ClarityChecker()), ("Review Grammar", GrammarReviewer()),
            ("Evaluate Thesis", ThesisEvaluator()), ("Analyze Evidence", EvidenceAnalyzer()),
            ("Style Advice", StyleAdvisor()), ("Suggest Improvements", ImprovementSuggester()),
            ("Score Essay", RubricScorer()), ("Full Feedback", FeedbackGenerator())]
    
    while True:
        table = Table(title="Feedback Tools")
        for i,(n,_) in enumerate(mods,1): table.add_row(str(i), n)
        table.add_row("0", "Exit")
        console.print(table)
        
        c = Prompt.ask("Select", choices=[str(i) for i in range(len(mods)+1)])
        if c == "0": break
        
        essay = Prompt.ask("Paste your essay")
        idx = int(c) - 1
        m = mods[idx][1]
        
        if hasattr(m, 'analyze_structure'): result = m.analyze_structure(essay)
        elif hasattr(m, 'evaluate_arguments'): result = m.evaluate_arguments(essay)
        elif hasattr(m, 'check_clarity'): result = m.check_clarity(essay)
        elif hasattr(m, 'review_grammar'): result = m.review_grammar(essay)
        elif hasattr(m, 'evaluate_thesis'): result = m.evaluate_thesis(essay)
        elif hasattr(m, 'analyze_evidence'): result = m.analyze_evidence(essay)
        elif hasattr(m, 'advise_style'): result = m.advise_style(essay)
        elif hasattr(m, 'suggest_improvements'): result = m.suggest_improvements(essay)
        elif hasattr(m, 'score_essay'): result = m.score_essay(essay)
        else: result = m.generate_feedback(essay)
        
        console.print(Panel(Markdown(str(result)), title=mods[idx][0], border_style="magenta"))

if __name__ == "__main__": main()
