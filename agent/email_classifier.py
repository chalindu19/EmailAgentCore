"""
Email Classifier Module
=======================
Purpose: Automatically detect the type/intent of an email to apply specialized generation strategies.

This module classifies emails into categories like follow-ups, introductions, requests, etc.
It uses lightweight classification to route to appropriate templates and prompts.

Author: EmailAgentCore Team
Last Updated: January 5, 2026
"""

from enum import Enum
from typing import Dict, List
import re


class EmailType(Enum):
    """Enum defining all supported email types with descriptions"""
    
    FOLLOW_UP = "follow_up"              # Following up on previous communication
    INTRODUCTION = "introduction"         # First-time outreach/introduction
    REQUEST = "request"                   # Asking for something (info, meeting, help)
    UPDATE = "update"                     # Status update or progress report
    THANK_YOU = "thank_you"              # Expressing gratitude
    APOLOGY = "apology"                   # Apologizing for something
    MEETING_REQUEST = "meeting_request"   # Scheduling a meeting
    PROPOSAL = "proposal"                 # Submitting a proposal or offer
    NEGOTIATION = "negotiation"           # Discussing terms or conditions
    CONFIRMATION = "confirmation"         # Confirming details or agreements
    REJECTION = "rejection"               # Declining an offer or request
    INQUIRY = "inquiry"                   # Asking questions
    FEEDBACK = "feedback"                 # Providing feedback or review
    GENERAL = "general"                   # General professional communication


class EmailClassifier:
    """
    Classifies email intent based on keywords and patterns.
    Uses rule-based classification for speed and reliability.
    """
    
    def __init__(self):
        """Initialize classifier with keyword patterns for each email type"""
        
        # OPTIMIZATION NOTE: These keywords were selected based on common business email patterns.
        # Future improvement: Could be replaced with a lightweight ML model for better accuracy.
        self.classification_patterns: Dict[EmailType, List[str]] = {
            EmailType.FOLLOW_UP: [
                r'\bfollow(?:ing)?\s+up\b',
                r'\bchecking\s+(?:in|back)\b',
                r'\bjust\s+wanted\s+to\s+circle\s+back\b',
                r'\bhaven\'?t\s+heard\s+back\b',
                r'\breaching\s+out\s+again\b',
                r'\bper\s+(?:my|our)\s+(?:last|previous)\b',
                r'\bfollowing\s+our\s+(?:last|previous)\b'
            ],
            
            EmailType.INTRODUCTION: [
                r'\bintroduc(?:e|ing)\b',
                r'\bmy\s+name\s+is\b',
                r'\bi\'?m\s+reaching\s+out\b',
                r'\bfirst\s+time\b',
                r'\bnew\s+(?:to|here)\b',
                r'\bconnect(?:ing)?\s+with\s+you\b',
                r'\bheard\s+about\s+you\b',
                r'\breferred\s+by\b'
            ],
            
            EmailType.REQUEST: [
                r'\b(?:could|can|would)\s+you\b',
                r'\basking\s+(?:for|if)\b',
                r'\bneed\s+(?:your|some)\b',
                r'\bi\'?d\s+like\s+to\s+request\b',
                r'\bwondering\s+if\b',
                r'\bwould\s+appreciate\b',
                r'\bhelp\s+(?:me|us)\s+with\b'
            ],
            
            EmailType.MEETING_REQUEST: [
                r'\bschedul(?:e|ing)\s+(?:a\s+)?(?:meeting|call|time)\b',
                r'\blet\'?s\s+(?:meet|chat|talk|connect)\b',
                r'\bavailable\s+(?:for|to)\b',
                r'\bbook\s+(?:a\s+)?(?:meeting|call|time)\b',
                r'\bcalendar\s+time\b',
                r'\bgrab\s+(?:a\s+)?(?:coffee|lunch)\b',
                r'\b(?:30|15|60)\s+minute[s]?\b'
            ],
            
            EmailType.UPDATE: [
                r'\bupdate\s+(?:on|about)\b',
                r'\bprogress\s+(?:report|update)\b',
                r'\bstatus\s+(?:of|on)\b',
                r'\bwanted\s+to\s+inform\b',
                r'\bkeep\s+you\s+(?:posted|updated)\b',
                r'\bquick\s+update\b',
                r'\bhere\'?s\s+what\'?s\s+happening\b'
            ],
            
            EmailType.THANK_YOU: [
                r'\bthank\s+you\b',
                r'\bthanks\b',
                r'\bgrateful\b',
                r'\bappreciate\b',
                r'\bthankful\b'
            ],
            
            EmailType.APOLOGY: [
                r'\bsorry\b',
                r'\bapologi[sz]e\b',
                r'\bmy\s+(?:bad|mistake)\b',
                r'\bregret\b',
                r'\bunfortunately\b'
            ],
            
            EmailType.PROPOSAL: [
                r'\bpropos(?:al|e|ing)\b',
                r'\bsubmit(?:ting)?\b',
                r'\boffer(?:ing)?\b',
                r'\bpitch\b',
                r'\bopportunity\s+to\b',
                r'\bwould\s+like\s+to\s+partner\b'
            ],
            
            EmailType.CONFIRMATION: [
                r'\bconfirm(?:ing)?\b',
                r'\bverify(?:ing)?\b',
                r'\bjust\s+to\s+make\s+sure\b',
                r'\bensure\s+(?:we\'?re|that)\b',
                r'\btouch\s+base\s+(?:to\s+)?confirm\b'
            ],
            
            EmailType.INQUIRY: [
                r'\bquestion\s+about\b',
                r'\basking\s+about\b',
                r'\bcurious\s+about\b',
                r'\bwondering\s+about\b',
                r'\bwhat\s+(?:is|are)\b',
                r'\bhow\s+(?:do|does)\b'
            ],
            
            EmailType.FEEDBACK: [
                r'\bfeedback\b',
                r'\breview\b',
                r'\bthoughts\s+on\b',
                r'\bopinion\s+(?:on|about)\b',
                r'\bcomments\s+(?:on|about)\b'
            ]
        }
    
    def classify(self, email_idea: str) -> EmailType:
        """
        Classify the email based on content analysis.
        
        Args:
            email_idea: The user's email idea/request as string
            
        Returns:
            EmailType: The detected email type
            
        Algorithm:
            1. Normalize the input text (lowercase)
            2. Check each pattern category for matches
            3. Return the type with most matches
            4. Default to GENERAL if no strong matches
        """
        
        # Normalize input for matching
        text_lower = email_idea.lower()
        
        # Count matches for each email type
        match_scores: Dict[EmailType, int] = {}
        
        for email_type, patterns in self.classification_patterns.items():
            score = 0
            for pattern in patterns:
                # Count number of pattern matches
                matches = re.findall(pattern, text_lower, re.IGNORECASE)
                score += len(matches)
            
            if score > 0:
                match_scores[email_type] = score
        
        # Return type with highest score, or GENERAL if no matches
        if match_scores:
            best_match = max(match_scores.items(), key=lambda x: x[1])
            return best_match[0]
        
        return EmailType.GENERAL
    
    def get_classification_confidence(self, email_idea: str) -> Dict[EmailType, float]:
        """
        Get confidence scores for all email types.
        
        Useful for debugging or when multiple classifications might apply.
        
        Args:
            email_idea: The user's email idea/request
            
        Returns:
            Dict mapping EmailType to confidence score (0.0 - 1.0)
        """
        
        text_lower = email_idea.lower()
        scores: Dict[EmailType, int] = {}
        
        # Calculate raw scores
        for email_type, patterns in self.classification_patterns.items():
            score = 0
            for pattern in patterns:
                matches = re.findall(pattern, text_lower, re.IGNORECASE)
                score += len(matches)
            scores[email_type] = score
        
        # Normalize to confidence percentages
        total_score = sum(scores.values())
        if total_score == 0:
            return {EmailType.GENERAL: 1.0}
        
        confidences = {
            email_type: score / total_score 
            for email_type, score in scores.items()
        }
        
        return confidences


# USAGE EXAMPLE (for future reference):
# classifier = EmailClassifier()
# email_type = classifier.classify("I wanted to follow up on our meeting last week")
# print(f"Detected type: {email_type}")
