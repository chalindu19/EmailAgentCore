"""
Email Quality Validator Module
================================
Purpose: Evaluate and score generated emails for quality, professionalism, and effectiveness.

This module provides automated quality checks to ensure emails meet professional standards
before sending. Scores help identify issues and track improvement over time.

Author: EmailAgentCore Team
Last Updated: January 5, 2026
"""

import re
from dataclasses import dataclass
from typing import List, Tuple, Dict


@dataclass
class EmailQualityScore:
    """
    Represents the quality assessment of an email.
    
    All scores are floats from 0.0 to 1.0 (higher is better).
    Overall score is weighted average of individual components.
    """
    
    overall: float                      # Overall quality score
    professionalism: float              # Professional tone and language
    clarity: float                       # Clear and understandable
    structure: float                     # Well-organized
    action_clarity: float                # Clear call-to-action
    conciseness: float                   # Appropriate length
    tone_consistency: float              # Consistent tone throughout
    
    issues: List[str]                    # List of detected issues
    suggestions: List[str]               # Improvement suggestions
    
    def is_acceptable(self, threshold: float = 0.7) -> bool:
        """Check if email meets minimum quality threshold"""
        return self.overall >= threshold
    
    def get_report(self) -> str:
        """Generate a human-readable quality report"""
        report = f"""
EMAIL QUALITY REPORT
====================
Overall Score: {self.overall:.2f}/1.00

Component Scores:
- Professionalism: {self.professionalism:.2f}
- Clarity: {self.clarity:.2f}
- Structure: {self.structure:.2f}
- Action Clarity: {self.action_clarity:.2f}
- Conciseness: {self.conciseness:.2f}
- Tone Consistency: {self.tone_consistency:.2f}
"""
        
        if self.issues:
            report += "\nIssues Detected:\n"
            for issue in self.issues:
                report += f"  ⚠ {issue}\n"
        
        if self.suggestions:
            report += "\nSuggestions:\n"
            for suggestion in self.suggestions:
                report += f"  💡 {suggestion}\n"
        
        return report


class EmailQualityValidator:
    """
    Validates email quality using rule-based analysis.
    
    DESIGN NOTE: Uses heuristics rather than ML for:
    - Speed (no model loading)
    - Explainability (clear why something failed)
    - Reliability (no model drift)
    
    FUTURE: Could be enhanced with ML model for more nuanced scoring.
    """
    
    def __init__(self):
        """Initialize validator with quality rules"""
        
        # AI-sounding phrases to avoid (indicates generic, robotic writing)
        self.ai_phrases = [
            r'i hope this (?:email|message) finds you well',
            r'i trust (?:this|you are)',
            r'please do not hesitate to',
            r'i would be delighted to',
            r'at your earliest convenience',
            r'thank you for your time and consideration',
            r'please feel free to',
            r'i look forward to hearing from you soon',
            r'thank you in advance',
            r'per our conversation',
            r'as per',
            r'kindly advise',
            r'revert back',
        ]
        
        # Professional red flags
        self.unprofessional_patterns = [
            r'!!!+',  # Multiple exclamation marks
            r'\?\?+',  # Multiple question marks
            r'URGENT',  # All caps urgent
            r'!!!',  # Triple exclamation
            r'pls\b',  # Text speak
            r'\bthx\b',  # Text speak
            r'\bu\b',  # Text speak
            r'\br\b',  # Text speak
            r'[\U0001F600-\U0001F64F]',  # Emojis
        ]
    
    def validate(self, email: str) -> EmailQualityScore:
        """
        Perform comprehensive quality validation on an email.
        
        Args:
            email: The complete email text (subject + body)
            
        Returns:
            EmailQualityScore: Detailed quality assessment
            
        VALIDATION PROCESS:
        1. Check professionalism (language, tone)
        2. Assess clarity (readability, structure)
        3. Evaluate structure (subject, paragraphs, closing)
        4. Check action clarity (clear next steps)
        5. Assess conciseness (length appropriateness)
        6. Verify tone consistency
        """
        
        issues = []
        suggestions = []
        
        # Score individual components
        prof_score, prof_issues, prof_sugg = self._check_professionalism(email)
        clarity_score, clarity_issues, clarity_sugg = self._check_clarity(email)
        structure_score, struct_issues, struct_sugg = self._check_structure(email)
        action_score, action_issues, action_sugg = self._check_action_clarity(email)
        concise_score, concise_issues, concise_sugg = self._check_conciseness(email)
        tone_score, tone_issues, tone_sugg = self._check_tone_consistency(email)
        
        # Aggregate issues and suggestions
        issues.extend(prof_issues)
        issues.extend(clarity_issues)
        issues.extend(struct_issues)
        issues.extend(action_issues)
        issues.extend(concise_issues)
        issues.extend(tone_issues)
        
        suggestions.extend(prof_sugg)
        suggestions.extend(clarity_sugg)
        suggestions.extend(struct_sugg)
        suggestions.extend(action_sugg)
        suggestions.extend(concise_sugg)
        suggestions.extend(tone_sugg)
        
        # Calculate weighted overall score
        # Professionalism and clarity weighted higher
        overall = (
            prof_score * 0.25 +
            clarity_score * 0.25 +
            structure_score * 0.15 +
            action_score * 0.15 +
            concise_score * 0.10 +
            tone_score * 0.10
        )
        
        return EmailQualityScore(
            overall=overall,
            professionalism=prof_score,
            clarity=clarity_score,
            structure=structure_score,
            action_clarity=action_score,
            conciseness=concise_score,
            tone_consistency=tone_score,
            issues=issues,
            suggestions=suggestions
        )
    
    def _check_professionalism(self, email: str) -> Tuple[float, List[str], List[str]]:
        """Check for professional language and tone"""
        issues = []
        suggestions = []
        score = 1.0
        
        email_lower = email.lower()
        
        # Check for AI-sounding phrases
        ai_phrase_count = 0
        for pattern in self.ai_phrases:
            if re.search(pattern, email_lower):
                ai_phrase_count += 1
        
        if ai_phrase_count > 0:
            score -= min(0.3, ai_phrase_count * 0.1)
            issues.append(f"Contains {ai_phrase_count} generic AI-sounding phrase(s)")
            suggestions.append("Replace generic phrases with more authentic language")
        
        # Check for unprofessional patterns
        for pattern in self.unprofessional_patterns:
            if re.search(pattern, email):
                score -= 0.15
                issues.append("Contains unprofessional formatting or language")
                suggestions.append("Use standard professional language")
                break
        
        # Check for all caps (shouting)
        words = email.split()
        caps_words = [w for w in words if len(w) > 3 and w.isupper()]
        if len(caps_words) > 2:
            score -= 0.1
            issues.append("Excessive use of ALL CAPS")
            suggestions.append("Avoid ALL CAPS except for acronyms")
        
        return max(0.0, score), issues, suggestions
    
    def _check_clarity(self, email: str) -> Tuple[float, List[str], List[str]]:
        """Check readability and clarity"""
        issues = []
        suggestions = []
        score = 1.0
        
        # Check average sentence length (very long sentences hurt clarity)
        sentences = re.split(r'[.!?]+', email)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        if sentences:
            avg_sentence_length = sum(len(s.split()) for s in sentences) / len(sentences)
            
            if avg_sentence_length > 30:
                score -= 0.2
                issues.append("Sentences are too long on average")
                suggestions.append("Break long sentences into shorter ones")
            elif avg_sentence_length < 5:
                score -= 0.1
                issues.append("Sentences are too short on average")
                suggestions.append("Combine very short sentences for better flow")
        
        # Check for vague language
        vague_terms = [r'\bstuff\b', r'\bthings\b', r'\bsoon\b', r'\basap\b', r'\basap\b']
        vague_count = sum(1 for term in vague_terms if re.search(term, email.lower()))
        
        if vague_count > 2:
            score -= 0.15
            issues.append("Contains vague language")
            suggestions.append("Be more specific (replace 'soon' with dates, etc.)")
        
        return max(0.0, score), issues, suggestions
    
    def _check_structure(self, email: str) -> Tuple[float, List[str], List[str]]:
        """Check email structure and organization"""
        issues = []
        suggestions = []
        score = 1.0
        
        # Check for subject line
        has_subject = bool(re.search(r'^Subject:', email, re.MULTILINE | re.IGNORECASE))
        if not has_subject:
            score -= 0.2
            issues.append("Missing clear subject line")
            suggestions.append("Add a specific subject line")
        
        # Check for greeting
        greetings = [r'^Hi\b', r'^Hello\b', r'^Hey\b', r'^Dear\b', r'^Good\s+(?:morning|afternoon|evening)\b']
        has_greeting = any(re.search(pattern, email, re.MULTILINE | re.IGNORECASE) for pattern in greetings)
        if not has_greeting:
            score -= 0.15
            issues.append("Missing greeting")
            suggestions.append("Start with a professional greeting")
        
        # Check for closing
        closings = [r'Best\s+regards', r'Regards', r'Thanks', r'Thank\s+you', r'Sincerely']
        has_closing = any(re.search(pattern, email, re.IGNORECASE) for pattern in closings)
        if not has_closing:
            score -= 0.1
            issues.append("Missing professional closing")
            suggestions.append("End with a professional closing")
        
        # Check paragraph structure (not a wall of text)
        paragraphs = email.split('\n\n')
        if len(paragraphs) == 1 and len(email) > 300:
            score -= 0.15
            issues.append("Email is a wall of text")
            suggestions.append("Break into paragraphs for better readability")
        
        return max(0.0, score), issues, suggestions
    
    def _check_action_clarity(self, email: str) -> Tuple[float, List[str], List[str]]:
        """Check if call-to-action is clear"""
        issues = []
        suggestions = []
        score = 1.0
        
        # Look for action words/phrases
        action_patterns = [
            r'\blet me know\b',
            r'\bplease\s+(?:send|provide|confirm|review|check)\b',
            r'\bcould you\b',
            r'\bcan you\b',
            r'\bwould you\b',
            r'\bneed\s+to\b',
            r'\bschedule\b',
            r'\breply\b',
            r'\brespond\b',
        ]
        
        has_clear_action = any(re.search(pattern, email.lower()) for pattern in action_patterns)
        
        if not has_clear_action and len(email) > 100:
            score -= 0.2
            issues.append("No clear call-to-action or next step")
            suggestions.append("Add a specific request or next step")
        
        # Check for question marks (questions usually indicate action needed)
        question_count = email.count('?')
        if question_count == 0 and not has_clear_action and len(email) > 150:
            score -= 0.1
            suggestions.append("Consider adding what you need from the recipient")
        
        return max(0.0, score), issues, suggestions
    
    def _check_conciseness(self, email: str) -> Tuple[float, List[str], List[str]]:
        """Check if email is appropriately concise"""
        issues = []
        suggestions = []
        score = 1.0
        
        word_count = len(email.split())
        
        # Different expectations for different lengths
        if word_count > 400:
            score -= 0.2
            issues.append("Email is quite long")
            suggestions.append("Consider if all information is necessary")
        elif word_count > 300:
            score -= 0.1
            suggestions.append("Email is on the longer side")
        
        # Check for redundancy patterns
        redundant_phrases = [
            r'in order to',  # can be just "to"
            r'due to the fact that',  # can be "because"
            r'at this point in time',  # can be "now"
            r'first and foremost',  # can be "first"
        ]
        
        redundancy_count = sum(1 for phrase in redundant_phrases if re.search(phrase, email.lower()))
        if redundancy_count > 0:
            score -= redundancy_count * 0.05
            suggestions.append("Remove redundant phrases for brevity")
        
        return max(0.0, score), issues, suggestions
    
    def _check_tone_consistency(self, email: str) -> Tuple[float, List[str], List[str]]:
        """Check for consistent tone throughout"""
        issues = []
        suggestions = []
        score = 1.0
        
        # Split into sections
        sections = email.split('\n\n')
        
        # Check for tone shifts (informal -> formal or vice versa)
        formal_markers = [r'\bhowever\b', r'\btherefore\b', r'\bfurthermore\b', r'\bmoreover\b']
        informal_markers = [r'\bgonna\b', r'\bwanna\b', r'\bkinda\b', r'\byeah\b', r'\bok\b']
        
        formal_count = sum(1 for marker in formal_markers if re.search(marker, email.lower()))
        informal_count = sum(1 for marker in informal_markers if re.search(marker, email.lower()))
        
        # Mixed tone is a problem
        if formal_count > 0 and informal_count > 0:
            score -= 0.15
            issues.append("Inconsistent tone (mixing formal and informal)")
            suggestions.append("Choose either formal or informal tone and stick with it")
        
        return max(0.0, score), issues, suggestions


# USAGE EXAMPLE (for future reference):
# validator = EmailQualityValidator()
# score = validator.validate(generated_email)
# 
# if score.is_acceptable():
#     print("Email quality is good!")
# else:
#     print(score.get_report())
#     # Maybe regenerate or ask user to edit
