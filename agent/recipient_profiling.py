"""
Recipient Profiling System Module
==================================
Purpose: Store and retrieve recipient-specific preferences and context for personalized emails.

This module manages recipient profiles to enable consistent, personalized communication
based on relationship history and preferences.

Author: EmailAgentCore Team
Last Updated: January 5, 2026
"""

import json
import os
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional
from datetime import datetime


@dataclass
class RecipientProfile:
    """
    Stores information about an email recipient for personalized communication.
    
    PRIVACY NOTE: This data should be treated as sensitive. Ensure compliance
    with data protection regulations (GDPR, etc.) in production.
    """
    
    email: str                              # Recipient's email address (unique ID)
    name: Optional[str] = None             # Full name
    relationship: str = "professional"      # Type of relationship
    formality_preference: float = 0.7       # Preferred formality level (0-1)
    preferred_style: str = "balanced"       # Communication style preference
    company: Optional[str] = None          # Company/organization
    role: Optional[str] = None             # Their role/title
    past_topics: Optional[List[str]] = None  # Topics discussed before
    notes: Optional[str] = None            # Additional context/notes
    last_contact: Optional[str] = None     # Last email date (ISO format)
    total_emails: int = 0                   # Total emails exchanged
    response_rate: float = 0.0              # Their response rate (0-1)
    avg_response_time_hours: Optional[float] = None  # Average response time
    
    def __post_init__(self):
        """Initialize mutable defaults"""
        if self.past_topics is None:
            self.past_topics = []
    
    def to_dict(self) -> Dict:
        """Convert profile to dictionary for JSON serialization"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'RecipientProfile':
        """Create profile from dictionary"""
        return cls(**data)
    
    def update_contact(self):
        """Update last contact timestamp and increment email count"""
        self.last_contact = datetime.now().isoformat()
        self.total_emails += 1
    
    def add_topic(self, topic: str):
        """Add a topic to discussion history (avoid duplicates)"""
        if self.past_topics is None:
            self.past_topics = []
        if topic and topic not in self.past_topics:
            self.past_topics.append(topic)
            # Keep only last 10 topics to avoid bloat
            if len(self.past_topics) > 10:
                self.past_topics = self.past_topics[-10:]


class RecipientProfileManager:
    """
    Manages storage and retrieval of recipient profiles.
    
    STORAGE: Uses JSON file for simplicity. For production, consider:
    - Database (PostgreSQL, MongoDB)
    - Encrypted storage
    - Cloud storage with proper access controls
    """
    
    def __init__(self, profiles_file: str = "data/recipient_profiles.json"):
        """
        Initialize the profile manager.
        
        Args:
            profiles_file: Path to JSON file storing profiles
        """
        self.profiles_file = profiles_file
        self.profiles: Dict[str, RecipientProfile] = {}
        self._ensure_data_directory()
        self._load_profiles()
    
    def _ensure_data_directory(self):
        """Create data directory if it doesn't exist"""
        data_dir = os.path.dirname(self.profiles_file)
        if data_dir and not os.path.exists(data_dir):
            os.makedirs(data_dir)
    
    def _load_profiles(self):
        """
        Load profiles from JSON file.
        
        SAFETY: Handles missing file gracefully (starts with empty profiles).
        """
        if not os.path.exists(self.profiles_file):
            self.profiles = {}
            return
        
        try:
            with open(self.profiles_file, 'r') as f:
                data = json.load(f)
                self.profiles = {
                    email: RecipientProfile.from_dict(profile_data)
                    for email, profile_data in data.items()
                }
        except Exception as e:
            print(f"Warning: Could not load profiles: {e}")
            self.profiles = {}
    
    def _save_profiles(self):
        """
        Save profiles to JSON file.
        
        SAFETY: Uses atomic write (write to temp, then rename) to prevent corruption.
        """
        try:
            # Convert profiles to dict format
            data = {
                email: profile.to_dict()
                for email, profile in self.profiles.items()
            }
            
            # Atomic write: write to temp file first
            temp_file = self.profiles_file + '.tmp'
            with open(temp_file, 'w') as f:
                json.dump(data, f, indent=2)
            
            # Rename temp to actual file (atomic on most systems)
            os.replace(temp_file, self.profiles_file)
            
        except Exception as e:
            print(f"Warning: Could not save profiles: {e}")
    
    def get_profile(self, email: str) -> Optional[RecipientProfile]:
        """
        Retrieve profile for a recipient.
        
        Args:
            email: Recipient's email address
            
        Returns:
            RecipientProfile if exists, None otherwise
        """
        return self.profiles.get(email.lower())
    
    def create_or_update_profile(self, email: str, **kwargs) -> RecipientProfile:
        """
        Create new profile or update existing one.
        
        Args:
            email: Recipient's email address
            **kwargs: Profile fields to set/update
            
        Returns:
            RecipientProfile: The created or updated profile
            
        USAGE:
        profile = manager.create_or_update_profile(
            email="john@company.com",
            name="John Doe",
            relationship="client",
            company="Acme Corp"
        )
        """
        email_lower = email.lower()
        
        if email_lower in self.profiles:
            # Update existing profile
            profile = self.profiles[email_lower]
            for key, value in kwargs.items():
                if hasattr(profile, key):
                    setattr(profile, key, value)
        else:
            # Create new profile
            profile = RecipientProfile(email=email_lower, **kwargs)
            self.profiles[email_lower] = profile
        
        self._save_profiles()
        return profile
    
    def get_or_create_profile(self, email: str) -> RecipientProfile:
        """
        Get existing profile or create a default one.
        
        Convenience method for ensuring a profile always exists.
        """
        profile = self.get_profile(email)
        if profile is None:
            profile = self.create_or_update_profile(email)
        return profile
    
    def delete_profile(self, email: str) -> bool:
        """
        Delete a recipient profile.
        
        Args:
            email: Recipient's email address
            
        Returns:
            bool: True if deleted, False if didn't exist
        """
        email_lower = email.lower()
        if email_lower in self.profiles:
            del self.profiles[email_lower]
            self._save_profiles()
            return True
        return False
    
    def get_context_summary(self, email: str) -> str:
        """
        Generate a context summary for LLM about this recipient.
        
        Args:
            email: Recipient's email address
            
        Returns:
            str: Formatted context summary for the LLM
            
        PURPOSE: Provides the LLM with relevant recipient context
        to personalize the email appropriately.
        """
        profile = self.get_profile(email)
        
        if profile is None:
            return "No previous context available for this recipient."
        
        summary_parts = []
        
        # Basic info
        if profile.name:
            summary_parts.append(f"Recipient: {profile.name}")
        if profile.company:
            summary_parts.append(f"Company: {profile.company}")
        if profile.role:
            summary_parts.append(f"Role: {profile.role}")
        
        # Relationship context
        summary_parts.append(f"Relationship: {profile.relationship}")
        summary_parts.append(f"Preferred formality: {profile.formality_preference:.1f}/1.0")
        summary_parts.append(f"Communication style: {profile.preferred_style}")
        
        # History
        if profile.total_emails > 0:
            summary_parts.append(f"Previous emails exchanged: {profile.total_emails}")
        
        if profile.last_contact:
            try:
                last_date = datetime.fromisoformat(profile.last_contact)
                days_ago = (datetime.now() - last_date).days
                summary_parts.append(f"Last contact: {days_ago} days ago")
            except:
                pass
        
        # Past topics
        if profile.past_topics:
            topics_str = ", ".join(profile.past_topics[-5:])  # Last 5 topics
            summary_parts.append(f"Recent topics: {topics_str}")
        
        # Notes
        if profile.notes:
            summary_parts.append(f"Notes: {profile.notes}")
        
        # Response patterns
        if profile.response_rate > 0:
            summary_parts.append(f"Response rate: {profile.response_rate:.0%}")
        
        if profile.avg_response_time_hours:
            summary_parts.append(f"Avg response time: {profile.avg_response_time_hours:.1f} hours")
        
        return "\n".join(summary_parts)
    
    def list_all_profiles(self) -> List[RecipientProfile]:
        """Get all stored profiles"""
        return list(self.profiles.values())
    
    def search_profiles(self, query: str) -> List[RecipientProfile]:
        """
        Search profiles by name, email, or company.
        
        Args:
            query: Search term
            
        Returns:
            List of matching profiles
        """
        query_lower = query.lower()
        matches = []
        
        for profile in self.profiles.values():
            if (query_lower in profile.email.lower() or
                (profile.name and query_lower in profile.name.lower()) or
                (profile.company and query_lower in profile.company.lower())):
                matches.append(profile)
        
        return matches


# USAGE EXAMPLE (for future reference):
# manager = RecipientProfileManager()
# 
# # Create/update a profile
# profile = manager.create_or_update_profile(
#     email="sarah@techcorp.com",
#     name="Sarah Johnson",
#     relationship="client",
#     company="TechCorp",
#     role="CTO",
#     formality_preference=0.8,
#     notes="Prefers data-driven emails, responds quickly"
# )
# 
# # Get context for email generation
# context = manager.get_context_summary("sarah@techcorp.com")
# 
# # Update after sending email
# profile.update_contact()
# profile.add_topic("Q1 Project Planning")
# manager._save_profiles()
