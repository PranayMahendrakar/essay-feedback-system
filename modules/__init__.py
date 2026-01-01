"""Essay Feedback System Modules"""
from .structure_analyzer import StructureAnalyzer
from .argument_evaluator import ArgumentEvaluator
from .clarity_checker import ClarityChecker
from .grammar_reviewer import GrammarReviewer
from .thesis_evaluator import ThesisEvaluator
from .evidence_analyzer import EvidenceAnalyzer
from .style_advisor import StyleAdvisor
from .improvement_suggester import ImprovementSuggester
from .rubric_scorer import RubricScorer
from .feedback_generator import FeedbackGenerator
__all__ = ['StructureAnalyzer', 'ArgumentEvaluator', 'ClarityChecker', 'GrammarReviewer', 'ThesisEvaluator',
           'EvidenceAnalyzer', 'StyleAdvisor', 'ImprovementSuggester', 'RubricScorer', 'FeedbackGenerator']
