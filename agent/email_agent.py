"""
Enhanced Professional Email Agent
===================================
Purpose: Generate high-quality, human-sounding professional emails with advanced features.

IMPROVEMENTS FROM ORIGINAL:
- Email type classification for specialized handling
- Template-based guidance for proven structures
- Tone adjustment controls
- Quality validation
- Multi-version generation
- Recipient profiling integration

Author: EmailAgentCore Team
Last Updated: January 5, 2026
"""

from openai import OpenAI
from typing import List, Optional, Tuple
from agent.email_classifier import EmailClassifier, EmailType
from agent.email_templates import EmailTemplateLibrary
from agent.tone_adjuster import ToneAdjuster, ToneSettings
from agent.quality_validator import EmailQualityValidator, EmailQualityScore


class ProfessionalEmailAgent:
    """
    Advanced email generation agent with multiple optimization features.
    
    ARCHITECTURE:
    1. Classify email intent
    2. Select appropriate template
    3. Apply tone settings
    4. Generate email(s)
    5. Validate quality
    6. Return best result(s)
    """
    
    def __init__(self, api_key: str, persona_summary: str):
        """
        Initialize the enhanced email agent.
        
        Args:
            api_key: OpenAI API key
            persona_summary: Persona context for email generation
        """
        self.client = OpenAI(api_key=api_key)
        self.persona_summary = persona_summary
        
        # Initialize all enhancement modules
        self.classifier = EmailClassifier()
        self.template_library = EmailTemplateLibrary()
        self.tone_adjuster = ToneAdjuster()
        self.quality_validator = EmailQualityValidator()

    def generate_email(
        self,
        idea: str,
        tone_settings: Optional[ToneSettings] = None,
        recipient_context: Optional[str] = None
    ) -> str:
        """
        Generate a single high-quality email.
        
        ENHANCED VERSION: Now uses classification, templates, and quality validation.
        
        Args:
            idea: The user's email idea/request
            tone_settings: Optional tone configuration (uses default if None)
            recipient_context: Optional recipient profile context
            
        Returns:
            str: Generated email
        """
        
        # Use default tone if not specified
        if tone_settings is None:
            tone_settings = ToneSettings()
        
        # STEP 1: Classify email type
        email_type = self.classifier.classify(idea)
        
        # STEP 2: Get appropriate template guidance
        template_guidance = self.template_library.get_template_guidance(email_type)
        
        # STEP 3: Get tone guidance
        tone_guidance = self.tone_adjuster.generate_tone_guidance(tone_settings)
        
        # STEP 4: Generate email with enhanced prompt
        email = self._generate_with_enhancements(
            idea=idea,
            email_type=email_type,
            template_guidance=template_guidance,
            tone_guidance=tone_guidance,
            recipient_context=recipient_context
        )
        
        return email
    
    def generate_email_variations(
        self,
        idea: str,
        count: int = 3,
        recipient_context: Optional[str] = None
    ) -> List[Tuple[str, EmailQualityScore, str]]:
        """
        Generate multiple email variations with different approaches.
        
        NEW FEATURE: Provides options for user to choose from.
        
        Args:
            idea: The user's email idea/request
            count: Number of variations to generate (default 3)
            recipient_context: Optional recipient profile context
            
        Returns:
            List of tuples: (email_text, quality_score, variation_description)
        """
        
        # STEP 1: Classify once (same for all variations)
        email_type = self.classifier.classify(idea)
        template_guidance = self.template_library.get_template_guidance(email_type)
        
        # STEP 2: Define tone variations
        tone_presets = [
            ("balanced", self.tone_adjuster.get_preset("default"), "Balanced professional tone"),
            ("formal", self.tone_adjuster.get_preset("formal"), "More formal and structured"),
            ("warm", self.tone_adjuster.get_preset("colleague"), "Warmer and friendlier"),
        ]
        
        # Use only requested number of variations
        tone_presets = tone_presets[:count]
        
        variations = []
        
        for preset_name, tone_settings, description in tone_presets:
            tone_guidance = self.tone_adjuster.generate_tone_guidance(tone_settings)
            
            # Generate email
            email = self._generate_with_enhancements(
                idea=idea,
                email_type=email_type,
                template_guidance=template_guidance,
                tone_guidance=tone_guidance,
                recipient_context=recipient_context
            )
            
            # Validate quality
            quality_score = self.quality_validator.validate(email)
            
            variations.append((email, quality_score, description))
        
        # Sort by quality score (best first)
        variations.sort(key=lambda x: x[1].overall, reverse=True)
        
        return variations
    
    def _generate_with_enhancements(
        self,
        idea: str,
        email_type: EmailType,
        template_guidance: str,
        tone_guidance: str,
        recipient_context: Optional[str] = None
    ) -> str:
        """
        Internal method: Generate email with all enhancements applied.
        
        Args:
            idea: User's email idea
            email_type: Classified email type
            template_guidance: Template structure guidance
            tone_guidance: Tone calibration guidance
            recipient_context: Optional recipient context
            
        Returns:
            str: Generated email
        """
        # Build comprehensive prompt with all context
        prompt = f"""
You are writing a professional business email. Study how experienced professionals write emails in corporate settings and mirror that authentic style.

PERSONA CONTEXT:
{self.persona_summary}

{template_guidance}

{tone_guidance}
"""
        
        # Add recipient context if available
        if recipient_context:
            prompt += f"""
RECIPIENT CONTEXT:
{recipient_context}
"""
        
        prompt += f"""
EMAIL REQUEST:
\"\"\"{idea}\"\"\"

WRITING GUIDELINES - Follow Professional Email Patterns:

**AVOID AI-SOUNDING LANGUAGE:**
❌ "I hope this email finds you well"
❌ "I trust this message finds you in good spirits"
❌ "Thank you for your time and consideration"
❌ "I would be delighted to..."
❌ "Please do not hesitate to reach out"
❌ Over-enthusiastic language with multiple exclamation points
❌ Unnecessarily flowery or overly formal phrasing
❌ Generic corporate buzzwords

**WRITE LIKE A REAL PROFESSIONAL:**
✓ Get to the point naturally after a simple greeting
✓ Use straightforward, direct language
✓ Keep sentences varied in length - mix short and medium
✓ Reference specific details, dates, and names when relevant
✓ Use contractions occasionally (I'm, we're, you're) for natural flow
✓ End with a simple, clear next step

**QUALITY CHECKLIST:**
- Subject line is specific and actionable (5-8 words)
- Opening is natural, not formulaic
- Every sentence adds value
- Call-to-action is clear and reasonable
- Closing is simple and genuine
- Could have been written by a senior professional

**SIGNATURE:**
Always end the email with this exact signature block:

Best regards,

Chalindu Yohan A. Fernando
Founder & CEO | Amor Developers (Pvt) Ltd.
(+94)70 363 6368
LinkedIn: chalinduyohan23
chalinduyohan.info

Write the complete email now. Use actual names/details from the request. No placeholders, no brackets, no [INSERT HERE]. Make it sound like it was written by an experienced professional who knows what they're doing.

OUTPUT:
Subject: [Actual subject line]

[Complete email ready to send]
"""

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an experienced business professional writing emails. Write naturally and directly. Avoid AI clichés. Match the communication style of successful professionals in modern corporate environments."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )

        content = response.choices[0].message.content
        if content is None:
            raise ValueError("OpenAI API returned no content")
        return content
