"""
Email History Tracking Module
===============================
Purpose: Log sent emails and outcomes for learning and continuous improvement.

This module tracks email performance over time, enabling data-driven improvements
and pattern recognition for what works best.

Author: EmailAgentCore Team
Last Updated: January 5, 2026
"""

import json
import os
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Any
from datetime import datetime
from enum import Enum


class EmailOutcome(Enum):
    """Possible outcomes for sent emails"""
    PENDING = "pending"                  # Sent, awaiting response
    RESPONDED = "responded"              # Recipient responded
    NO_RESPONSE = "no_response"          # No response received
    MEETING_SCHEDULED = "meeting_scheduled"  # Meeting was scheduled
    ACTION_COMPLETED = "action_completed"    # Requested action was completed
    REJECTED = "rejected"                # Request was declined
    BOUNCED = "bounced"                  # Email bounced


class SentimentType(Enum):
    """Sentiment of recipient's response"""
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"
    UNKNOWN = "unknown"


@dataclass
class EmailHistoryEntry:
    """
    Records a single email's metadata and outcome.
    
    PRIVACY NOTE: Store only metadata, not full email content (for privacy/storage).
    If full content is needed, ensure proper encryption and access controls.
    """
    
    id: str                                 # Unique ID for this email
    timestamp: str                          # When sent (ISO format)
    recipient_email: str                    # Recipient's email
    email_type: str                         # Type of email (from classifier)
    subject: Optional[str] = None          # Email subject line
    word_count: int = 0                     # Length of email
    tone_formality: float = 0.7             # Formality setting used
    tone_warmth: float = 0.6                # Warmth setting used
    tone_directness: float = 0.8            # Directness setting used
    quality_score: float = 0.0              # Quality validator score
    
    # Outcome tracking
    outcome: str = EmailOutcome.PENDING.value
    responded: bool = False
    response_time_hours: Optional[float] = None
    response_sentiment: str = SentimentType.UNKNOWN.value
    
    # Success metrics
    achieved_goal: Optional[bool] = None    # Did email achieve its purpose?
    notes: Optional[str] = None             # Additional notes
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'EmailHistoryEntry':
        """Create entry from dictionary"""
        return cls(**data)
    
    def update_outcome(
        self,
        outcome: EmailOutcome,
        response_time_hours: Optional[float] = None,
        sentiment: Optional[SentimentType] = None,
        achieved_goal: Optional[bool] = None,
        notes: Optional[str] = None
    ):
        """Update email outcome with response information"""
        self.outcome = outcome.value
        
        if outcome in [EmailOutcome.RESPONDED, EmailOutcome.MEETING_SCHEDULED, EmailOutcome.ACTION_COMPLETED]:
            self.responded = True
        
        if response_time_hours is not None:
            self.response_time_hours = response_time_hours
        
        if sentiment is not None:
            self.response_sentiment = sentiment.value
        
        if achieved_goal is not None:
            self.achieved_goal = achieved_goal
        
        if notes is not None:
            if self.notes:
                self.notes += f"\n{notes}"
            else:
                self.notes = notes


class EmailHistoryManager:
    """
    Manages email history storage and analytics.
    
    FEATURES:
    - Log sent emails
    - Track outcomes
    - Generate analytics
    - Identify successful patterns
    """
    
    def __init__(self, history_file: str = "data/email_history.json"):
        """
        Initialize history manager.
        
        Args:
            history_file: Path to JSON file storing history
        """
        self.history_file = history_file
        self.history: List[EmailHistoryEntry] = []
        self._ensure_data_directory()
        self._load_history()
    
    def _ensure_data_directory(self):
        """Create data directory if it doesn't exist"""
        data_dir = os.path.dirname(self.history_file)
        if data_dir and not os.path.exists(data_dir):
            os.makedirs(data_dir)
    
    def _load_history(self):
        """Load history from JSON file"""
        if not os.path.exists(self.history_file):
            self.history = []
            return
        
        try:
            with open(self.history_file, 'r') as f:
                data = json.load(f)
                self.history = [EmailHistoryEntry.from_dict(entry) for entry in data]
        except Exception as e:
            print(f"Warning: Could not load email history: {e}")
            self.history = []
    
    def _save_history(self):
        """Save history to JSON file"""
        try:
            data = [entry.to_dict() for entry in self.history]
            
            # Atomic write
            temp_file = self.history_file + '.tmp'
            with open(temp_file, 'w') as f:
                json.dump(data, f, indent=2)
            
            os.replace(temp_file, self.history_file)
            
        except Exception as e:
            print(f"Warning: Could not save email history: {e}")
    
    def log_email(
        self,
        recipient_email: str,
        email_type: str,
        subject: Optional[str] = None,
        word_count: int = 0,
        tone_formality: float = 0.7,
        tone_warmth: float = 0.6,
        tone_directness: float = 0.8,
        quality_score: float = 0.0
    ) -> EmailHistoryEntry:
        """
        Log a newly sent email.
        
        Args:
            recipient_email: Recipient's email address
            email_type: Type of email (from classifier)
            subject: Email subject line
            word_count: Word count of email body
            tone_formality: Formality setting used
            tone_warmth: Warmth setting used
            tone_directness: Directness setting used
            quality_score: Quality validator score
            
        Returns:
            EmailHistoryEntry: The created history entry
            
        USAGE: Call this immediately after sending an email.
        """
        
        entry = EmailHistoryEntry(
            id=self._generate_id(),
            timestamp=datetime.now().isoformat(),
            recipient_email=recipient_email,
            email_type=email_type,
            subject=subject,
            word_count=word_count,
            tone_formality=tone_formality,
            tone_warmth=tone_warmth,
            tone_directness=tone_directness,
            quality_score=quality_score
        )
        
        self.history.append(entry)
        self._save_history()
        
        return entry
    
    def _generate_id(self) -> str:
        """Generate unique ID for email entry"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        return f"email_{timestamp}_{len(self.history)}"
    
    def update_outcome(
        self,
        email_id: str,
        outcome: EmailOutcome,
        response_time_hours: Optional[float] = None,
        sentiment: Optional[SentimentType] = None,
        achieved_goal: Optional[bool] = None,
        notes: Optional[str] = None
    ) -> bool:
        """
        Update outcome for a previously logged email.
        
        Args:
            email_id: ID of the email to update
            outcome: The outcome status
            response_time_hours: Hours until response (if applicable)
            sentiment: Sentiment of response (if applicable)
            achieved_goal: Whether email achieved its purpose
            notes: Additional notes
            
        Returns:
            bool: True if updated, False if email not found
            
        USAGE: Call this when you receive a response or determine outcome.
        """
        
        for entry in self.history:
            if entry.id == email_id:
                entry.update_outcome(outcome, response_time_hours, sentiment, achieved_goal, notes)
                self._save_history()
                return True
        
        return False
    
    def get_analytics(self) -> Dict:
        """
        Generate analytics from email history.
        
        Returns:
            Dict: Analytics including response rates, avg times, success patterns
            
        PURPOSE: Identify what's working and what's not.
        """
        
        if not self.history:
            return {"total_emails": 0, "message": "No email history available"}
        
        total = len(self.history)
        responded = sum(1 for e in self.history if e.responded)
        
        # Calculate averages
        response_times = [e.response_time_hours for e in self.history if e.response_time_hours is not None]
        avg_response_time = sum(response_times) / len(response_times) if response_times else None
        
        quality_scores = [e.quality_score for e in self.history if e.quality_score > 0]
        avg_quality = sum(quality_scores) / len(quality_scores) if quality_scores else 0
        
        # Success rate (when goal achievement is tracked)
        tracked_outcomes = [e for e in self.history if e.achieved_goal is not None]
        success_rate = (
            sum(1 for e in tracked_outcomes if e.achieved_goal) / len(tracked_outcomes)
            if tracked_outcomes else None
        )
        
        # Email type distribution
        type_counts = {}
        for entry in self.history:
            type_counts[entry.email_type] = type_counts.get(entry.email_type, 0) + 1
        
        # Response rates by type
        type_response_rates = {}
        for email_type in type_counts.keys():
            type_emails = [e for e in self.history if e.email_type == email_type]
            type_responded = sum(1 for e in type_emails if e.responded)
            type_response_rates[email_type] = type_responded / len(type_emails) if type_emails else 0
        
        analytics = {
            "total_emails": total,
            "response_rate": responded / total if total > 0 else 0,
            "avg_response_time_hours": avg_response_time,
            "avg_quality_score": avg_quality,
            "success_rate": success_rate,
            "email_type_distribution": type_counts,
            "response_rates_by_type": type_response_rates
        }
        
        return analytics
    
    def get_best_practices(self) -> Dict[str, Any]:
        """
        Identify best practices based on successful emails.
        
        Returns:
            Dict: Patterns associated with successful outcomes
            
        MACHINE LEARNING LITE: Simple pattern recognition.
        Future: Could be replaced with proper ML model.
        """
        
        # Find successful emails (responded + achieved goal)
        successful = [
            e for e in self.history
            if e.responded and (e.achieved_goal is True or e.achieved_goal is None)
        ]
        
        if not successful:
            return {"message": "Not enough data yet for pattern recognition"}
        
        # Calculate optimal settings
        avg_formality = sum(e.tone_formality for e in successful) / len(successful)
        avg_warmth = sum(e.tone_warmth for e in successful) / len(successful)
        avg_directness = sum(e.tone_directness for e in successful) / len(successful)
        avg_word_count = sum(e.word_count for e in successful) / len(successful)
        
        best_practices = {
            "optimal_tone_settings": {
                "formality": round(avg_formality, 2),
                "warmth": round(avg_warmth, 2),
                "directness": round(avg_directness, 2)
            },
            "optimal_word_count": round(avg_word_count),
            "most_successful_email_types": self._get_most_successful_types(),
            "sample_count": len(successful)
        }
        
        return best_practices
    
    def _get_most_successful_types(self) -> List[str]:
        """Identify which email types have highest success rates"""
        
        type_stats = {}
        
        for entry in self.history:
            if entry.email_type not in type_stats:
                type_stats[entry.email_type] = {"total": 0, "successful": 0}
            
            type_stats[entry.email_type]["total"] += 1
            
            if entry.responded and (entry.achieved_goal is True or entry.achieved_goal is None):
                type_stats[entry.email_type]["successful"] += 1
        
        # Calculate success rates and sort
        success_rates = [
            (email_type, stats["successful"] / stats["total"])
            for email_type, stats in type_stats.items()
            if stats["total"] >= 3  # Minimum sample size
        ]
        
        success_rates.sort(key=lambda x: x[1], reverse=True)
        
        return [email_type for email_type, rate in success_rates[:5]]
    
    def get_history_summary(self) -> str:
        """Generate human-readable history summary"""
        
        analytics = self.get_analytics()
        
        if analytics.get("total_emails", 0) == 0:
            return "No email history available yet."
        
        summary = f"""
EMAIL HISTORY SUMMARY
=====================
Total Emails Sent: {analytics['total_emails']}
Response Rate: {analytics['response_rate']:.1%}
"""
        
        if analytics.get('avg_response_time_hours'):
            summary += f"Avg Response Time: {analytics['avg_response_time_hours']:.1f} hours\n"
        
        summary += f"Avg Quality Score: {analytics['avg_quality_score']:.2f}/1.00\n"
        
        if analytics.get('success_rate') is not None:
            summary += f"Goal Achievement Rate: {analytics['success_rate']:.1%}\n"
        
        summary += "\nEmail Types:\n"
        for email_type, count in analytics['email_type_distribution'].items():
            response_rate = analytics['response_rates_by_type'].get(email_type, 0)
            summary += f"  - {email_type}: {count} sent, {response_rate:.1%} response rate\n"
        
        return summary


# USAGE EXAMPLE (for future reference):
# manager = EmailHistoryManager()
# 
# # Log a sent email
# entry = manager.log_email(
#     recipient_email="client@company.com",
#     email_type="follow_up",
#     subject="Following up on proposal",
#     word_count=150,
#     tone_formality=0.7,
#     quality_score=0.85
# )
# 
# # Later, update outcome
# manager.update_outcome(
#     email_id=entry.id,
#     outcome=EmailOutcome.RESPONDED,
#     response_time_hours=4.5,
#     sentiment=SentimentType.POSITIVE,
#     achieved_goal=True
# )
# 
# # Get analytics
# analytics = manager.get_analytics()
# print(manager.get_history_summary())
