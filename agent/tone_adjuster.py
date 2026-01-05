"""
Tone Adjustment System Module
==============================
Purpose: Provide fine-grained control over email tone characteristics.

This module allows users to adjust formality, warmth, and directness levels
to match different relationships and contexts.

Author: EmailAgentCore Team
Last Updated: January 5, 2026
"""

from dataclasses import dataclass
from typing import Dict


@dataclass
class ToneSettings:
    """
    Represents tone configuration for email generation.
    
    Each parameter is a float from 0.0 to 1.0:
    - 0.0 represents minimum of that characteristic
    - 1.0 represents maximum of that characteristic
    
    DESIGN NOTE: Default values (0.7, 0.6, 0.8) work well for most
    professional B2B communications.
    """
    
    formality: float = 0.7      # 0.0=casual, 1.0=very formal
    warmth: float = 0.6          # 0.0=cold/distant, 1.0=warm/friendly
    directness: float = 0.8      # 0.0=indirect/vague, 1.0=very direct
    
    def __post_init__(self):
        """Validate tone settings are within acceptable range"""
        self._validate_range("formality", self.formality)
        self._validate_range("warmth", self.warmth)
        self._validate_range("directness", self.directness)
    
    def _validate_range(self, name: str, value: float):
        """Ensure value is between 0.0 and 1.0"""
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"{name} must be between 0.0 and 1.0, got {value}")


class ToneAdjuster:
    """
    Converts tone settings into natural language guidance for the LLM.
    
    This class translates numeric tone values into descriptive instructions
    that the LLM can understand and apply.
    """
    
    def __init__(self):
        """Initialize tone descriptions for different levels"""
        
        # OPTIMIZATION NOTE: These descriptions were crafted to produce
        # distinct, recognizable tone differences in LLM output.
        # Tested with GPT-4 and Claude models.
        
        self.formality_levels = {
            "very_low": "Use casual, conversational language. Contractions are encouraged. Like chatting with a colleague.",
            "low": "Relaxed professional tone. Natural and friendly, but still business-appropriate.",
            "medium": "Standard professional tone. Clear and respectful without being stiff.",
            "high": "Formal professional language. Structured and polished.",
            "very_high": "Highly formal. Traditional business language, ceremonial tone."
        }
        
        self.warmth_levels = {
            "very_low": "Stay strictly factual. No personal touches. Pure business.",
            "low": "Professional and courteous but maintain distance. Minimal personal connection.",
            "medium": "Friendly and professional. Balance warmth with professionalism.",
            "high": "Warm and personable. Show genuine interest and care.",
            "very_high": "Very warm and personal. Strong relationship-building tone."
        }
        
        self.directness_levels = {
            "very_low": "Be subtle and indirect. Use careful, hedging language.",
            "low": "Gentle approach. Soften requests and statements.",
            "medium": "Clear and straightforward. Balance directness with politeness.",
            "high": "Very direct. Get straight to the point. No fluff.",
            "very_high": "Extremely direct and concise. Minimal preamble or softening."
        }
    
    def _map_level(self, value: float) -> str:
        """
        Map numeric value (0.0-1.0) to descriptive level.
        
        Args:
            value: Float between 0.0 and 1.0
            
        Returns:
            str: Level descriptor (very_low, low, medium, high, very_high)
        """
        if value < 0.2:
            return "very_low"
        elif value < 0.4:
            return "low"
        elif value < 0.6:
            return "medium"
        elif value < 0.8:
            return "high"
        else:
            return "very_high"
    
    def generate_tone_guidance(self, settings: ToneSettings) -> str:
        """
        Convert tone settings into LLM-compatible instructions.
        
        Args:
            settings: ToneSettings object with formality, warmth, directness
            
        Returns:
            str: Natural language guidance for the LLM
            
        USAGE: Include this in the LLM prompt to control tone.
        """
        
        formality_level = self._map_level(settings.formality)
        warmth_level = self._map_level(settings.warmth)
        directness_level = self._map_level(settings.directness)
        
        guidance = f"""
TONE CALIBRATION:

Formality Level ({settings.formality:.1f}/1.0):
{self.formality_levels[formality_level]}

Warmth Level ({settings.warmth:.1f}/1.0):
{self.warmth_levels[warmth_level]}

Directness Level ({settings.directness:.1f}/1.0):
{self.directness_levels[directness_level]}

Apply these tone characteristics consistently throughout the email while maintaining
professionalism and clarity.
"""
        return guidance
    
    def get_preset(self, preset_name: str) -> ToneSettings:
        """
        Get predefined tone presets for common scenarios.
        
        Args:
            preset_name: Name of preset (see presets dict for all options)
            
        Returns:
            ToneSettings: Configured tone settings
            
        PRESETS EXPLAINED:
        - default: Balanced professional (most situations)
        - executive: Direct & efficient (C-level, busy stakeholders)
        - colleague: Friendly & collaborative (team members, peers)
        - client: Relationship-focused (external clients, partners)
        - formal: Traditional business (legal, official, senior leadership)
        - friendly: Warm & approachable (known contacts, recurring communication)
        - cold_outreach: Professional but engaging (first contact, sales)
        - urgent: Clear & action-focused (time-sensitive matters)
        - apologetic: Empathetic & sincere (addressing issues, apologies)
        - follow_up: Persistent but polite (checking in without pressure)
        """
        
        presets: Dict[str, ToneSettings] = {
            "default": ToneSettings(formality=0.7, warmth=0.6, directness=0.8),
            "executive": ToneSettings(formality=0.8, warmth=0.5, directness=0.95),
            "colleague": ToneSettings(formality=0.5, warmth=0.85, directness=0.8),
            "client": ToneSettings(formality=0.75, warmth=0.75, directness=0.65),
            "formal": ToneSettings(formality=0.95, warmth=0.3, directness=0.7),
            "friendly": ToneSettings(formality=0.4, warmth=0.9, directness=0.75),
            "cold_outreach": ToneSettings(formality=0.7, warmth=0.7, directness=0.6),
            "urgent": ToneSettings(formality=0.6, warmth=0.4, directness=0.95),
            "apologetic": ToneSettings(formality=0.7, warmth=0.85, directness=0.5),
            "follow_up": ToneSettings(formality=0.65, warmth=0.7, directness=0.75)
        }
        
        return presets.get(preset_name.lower(), presets["default"])


# USAGE EXAMPLE (for future reference):
# # Using custom settings
# tone_adjuster = ToneAdjuster()
# custom_tone = ToneSettings(formality=0.8, warmth=0.4, directness=0.9)
# guidance = tone_adjuster.generate_tone_guidance(custom_tone)
# 
# # Using presets
# client_tone = tone_adjuster.get_preset("client")
# guidance = tone_adjuster.generate_tone_guidance(client_tone)
