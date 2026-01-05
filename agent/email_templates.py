"""
Email Template Library Module
==============================
Purpose: Provide proven email structures for different scenarios to ensure quality and consistency.

This module contains professionally-crafted email templates that serve as foundation
for different email types. Templates are filled intelligently and customized per use.

Author: EmailAgentCore Team
Last Updated: January 5, 2026
"""

from typing import Dict, Optional
from agent.email_classifier import EmailType


class EmailTemplate:
    """
    Represents a single email template with structure guidelines.
    
    Templates are not rigid - they provide patterns and best practices
    that the LLM uses as guidance while maintaining flexibility.
    """
    
    def __init__(
        self,
        name: str,
        structure: str,
        tone_guidance: str,
        key_elements: list,
        examples: Optional[str] = None
    ):
        """
        Initialize an email template.
        
        Args:
            name: Template name/identifier
            structure: The structural pattern to follow
            tone_guidance: How the tone should be calibrated
            key_elements: Must-include elements
            examples: Optional example patterns
        """
        self.name = name
        self.structure = structure
        self.tone_guidance = tone_guidance
        self.key_elements = key_elements
        self.examples = examples


class EmailTemplateLibrary:
    """
    Central repository for all email templates.
    
    DESIGN DECISION: Templates provide guidance rather than rigid structure.
    This allows the LLM to adapt while maintaining proven patterns.
    """
    
    def __init__(self):
        """Initialize the template library with all predefined templates"""
        self.templates: Dict[EmailType, EmailTemplate] = self._load_templates()
    
    def _load_templates(self) -> Dict[EmailType, EmailTemplate]:
        """
        Load all email templates into memory.
        
        MAINTENANCE NOTE: When adding new email types, add templates here.
        Each template should be based on proven business communication patterns.
        """
        
        return {
            # FOLLOW-UP EMAIL TEMPLATE
            EmailType.FOLLOW_UP: EmailTemplate(
                name="Professional Follow-up",
                structure="""
                1. Brief greeting (Hi [Name])
                2. Clear reference to what you're following up on
                3. Brief context if needed (1 sentence max)
                4. Specific ask or next step
                5. Simple closing
                """,
                tone_guidance="Polite but not apologetic. Professional but not pushy.",
                key_elements=[
                    "Reference to previous communication",
                    "Clear timeframe mention",
                    "Specific action requested",
                    "Understanding if busy"
                ],
                examples="""
                Good: "Hi Sarah, I wanted to follow up on the proposal I sent last Tuesday. Have you had a chance to review it? Let me know if you need any clarification."
                Avoid: "I hope this email finds you well. I apologize for bothering you again but..."
                """
            ),
            
            # INTRODUCTION EMAIL TEMPLATE
            EmailType.INTRODUCTION: EmailTemplate(
                name="Professional Introduction",
                structure="""
                1. Greeting with name
                2. Who you are (1 sentence)
                3. Why you're reaching out (connection/purpose)
                4. What you're proposing (specific, valuable)
                5. Easy next step
                """,
                tone_guidance="Confident but humble. Clear value proposition.",
                key_elements=[
                    "Credibility establishment",
                    "Clear reason for contact",
                    "Value proposition for recipient",
                    "Low-friction call to action"
                ],
                examples="""
                Good: "Hi Michael, I'm Alex from TechCo. Jane mentioned you're looking to improve your data pipeline. We specialize in exactly that. Would you be open to a quick 15-min call?"
                Avoid: "I would be delighted to have the opportunity to introduce myself and discuss potential synergies..."
                """
            ),
            
            # REQUEST EMAIL TEMPLATE
            EmailType.REQUEST: EmailTemplate(
                name="Professional Request",
                structure="""
                1. Greeting
                2. Brief context (why this matters)
                3. Specific, clear request
                4. Why it helps/timeline if relevant
                5. Appreciation + easy opt-out
                """,
                tone_guidance="Clear and direct. Respectful of their time.",
                key_elements=[
                    "Specific ask (no ambiguity)",
                    "Why it matters",
                    "Reasonable timeframe",
                    "Make it easy to say yes or no"
                ],
                examples="""
                Good: "Hi Lisa, I'm working on Q1 planning and need your team's capacity numbers. Could you send them by Friday? If that's tight, even rough estimates would help."
                Avoid: "I was wondering if maybe you might be able to possibly help me with..."
                """
            ),
            
            # MEETING REQUEST TEMPLATE
            EmailType.MEETING_REQUEST: EmailTemplate(
                name="Meeting Request",
                structure="""
                1. Greeting
                2. Purpose of meeting (specific)
                3. Proposed duration
                4. Value/outcome for them
                5. Propose times or ask for availability
                """,
                tone_guidance="Respectful of calendar time. Clear purpose.",
                key_elements=[
                    "Clear meeting purpose",
                    "Specific duration (15/30/60 min)",
                    "What they'll get from it",
                    "Flexible on timing"
                ],
                examples="""
                Good: "Hi Tom, I'd like to get your input on the new feature roadmap. 30 minutes next week? Tuesday 2pm or Wednesday morning work for you?"
                Avoid: "I hope you're having a great day! I was wondering if we could perhaps schedule some time to chat about various topics..."
                """
            ),
            
            # UPDATE EMAIL TEMPLATE
            EmailType.UPDATE: EmailTemplate(
                name="Status Update",
                structure="""
                1. Greeting + "Quick update on [topic]"
                2. Key progress points (bullets work well)
                3. What's next
                4. Any blockers or needs (if applicable)
                5. Simple close
                """,
                tone_guidance="Factual and clear. Positive but honest.",
                key_elements=[
                    "Specific progress indicators",
                    "Clear next steps",
                    "Honest about challenges",
                    "Action items if any"
                ],
                examples="""
                Good: "Hi team, Quick update on the migration: Database moved successfully, API integration 80% done, targeting Friday completion. Let me know if questions."
                Avoid: "I hope everyone is doing well. I wanted to provide a comprehensive overview of all activities..."
                """
            ),
            
            # THANK YOU EMAIL TEMPLATE
            EmailType.THANK_YOU: EmailTemplate(
                name="Thank You",
                structure="""
                1. Greeting
                2. Specific thanks (what exactly you're thanking for)
                3. Impact/why it mattered (1-2 sentences)
                4. Forward-looking statement if appropriate
                5. Warm close
                """,
                tone_guidance="Genuine and specific. Not over-the-top.",
                key_elements=[
                    "Specific appreciation",
                    "Why it mattered",
                    "Personal touch",
                    "Brief and sincere"
                ],
                examples="""
                Good: "Hi Rachel, Thanks for jumping on that call yesterday. Your insights on the architecture helped us avoid a major issue. Really appreciate it."
                Avoid: "I cannot begin to express my deepest gratitude for your invaluable assistance..."
                """
            ),
            
            # APOLOGY EMAIL TEMPLATE
            EmailType.APOLOGY: EmailTemplate(
                name="Professional Apology",
                structure="""
                1. Greeting
                2. Clear apology (no excuses first)
                3. Brief explanation if warranted
                4. What you're doing to fix it
                5. Commitment to improvement
                """,
                tone_guidance="Sincere and accountable. No deflection.",
                key_elements=[
                    "Direct apology",
                    "Acknowledgment of impact",
                    "Corrective action",
                    "No blame-shifting"
                ],
                examples="""
                Good: "Hi David, I apologize for missing the deadline. I underestimated the scope. The report will be ready by tomorrow noon. I'll build in more buffer going forward."
                Avoid: "I'm sorry if there was any confusion or misunderstanding on my part regarding the various circumstances..."
                """
            ),
            
            # PROPOSAL EMAIL TEMPLATE
            EmailType.PROPOSAL: EmailTemplate(
                name="Proposal",
                structure="""
                1. Greeting + context
                2. The proposal/offer (clear and specific)
                3. Key benefits (3-4 points max)
                4. Next steps
                5. Open for discussion
                """,
                tone_guidance="Confident but not salesy. Value-focused.",
                key_elements=[
                    "Clear proposal statement",
                    "Concrete benefits",
                    "Proof points if available",
                    "Easy next step"
                ],
                examples="""
                Good: "Hi Emma, I'd like to propose we migrate to the cloud architecture. Benefits: 40% cost reduction, better scalability, easier maintenance. Can we discuss next week?"
                Avoid: "I am pleased to present a revolutionary paradigm-shifting solution that will transform your entire..."
                """
            ),
            
            # CONFIRMATION EMAIL TEMPLATE
            EmailType.CONFIRMATION: EmailTemplate(
                name="Confirmation",
                structure="""
                1. Greeting
                2. What you're confirming (specific)
                3. Key details (bullets are good)
                4. Ask to confirm or correct
                5. Simple close
                """,
                tone_guidance="Clear and factual. Double-check critical details.",
                key_elements=[
                    "Specific confirmation request",
                    "All critical details listed",
                    "Easy to verify format",
                    "Action if something is wrong"
                ],
                examples="""
                Good: "Hi James, Confirming our call: Thursday Jan 12, 2pm EST, Zoom link below. Let me know if anything needs to change."
                Avoid: "I just wanted to reach out and ensure that we're all on the same page regarding..."
                """
            ),
            
            # INQUIRY EMAIL TEMPLATE
            EmailType.INQUIRY: EmailTemplate(
                name="Inquiry",
                structure="""
                1. Greeting
                2. Brief context (why you're asking)
                3. Specific questions (numbered if multiple)
                4. When you need answers (if time-sensitive)
                5. Thanks + close
                """,
                tone_guidance="Curious and respectful. Make questions clear.",
                key_elements=[
                    "Specific, answerable questions",
                    "Context for why you're asking",
                    "Clear on urgency",
                    "Easy to respond to"
                ],
                examples="""
                Good: "Hi Anna, I'm planning the Q2 budget. Two quick questions: 1) What's your team's expected headcount? 2) Any major tool purchases planned? Need this by Friday if possible."
                Avoid: "I was wondering if you could possibly help me understand various aspects of..."
                """
            ),
            
            # FEEDBACK EMAIL TEMPLATE
            EmailType.FEEDBACK: EmailTemplate(
                name="Feedback",
                structure="""
                1. Greeting + purpose
                2. Positive aspects (specific)
                3. Areas for improvement (constructive)
                4. Suggestions if helpful
                5. Supportive close
                """,
                tone_guidance="Balanced and constructive. Specific examples.",
                key_elements=[
                    "Specific examples",
                    "Balanced perspective",
                    "Actionable suggestions",
                    "Supportive tone"
                ],
                examples="""
                Good: "Hi Chris, Thoughts on the presentation: The data analysis was solid. The flow could be clearer—maybe start with the conclusion? Happy to discuss."
                Avoid: "Overall I think there were some good points but also areas that could potentially be enhanced..."
                """
            ),
            
            # GENERAL EMAIL TEMPLATE (fallback)
            EmailType.GENERAL: EmailTemplate(
                name="General Professional",
                structure="""
                1. Natural greeting
                2. State purpose clearly
                3. Provide necessary context
                4. Make request or share information
                5. Clear closing with action if needed
                """,
                tone_guidance="Professional, clear, and authentic.",
                key_elements=[
                    "Clear purpose",
                    "Logical flow",
                    "Appropriate detail level",
                    "Action-oriented closing"
                ],
                examples="""
                Good: "Hi Sam, Wanted to touch base about the project timeline. We're on track for the January deadline, but I'd like to align on priorities. Can we sync this week?"
                Avoid: Generic corporate-speak
                """
            )
        }
    
    def get_template(self, email_type: EmailType) -> EmailTemplate:
        """
        Retrieve template for specific email type.
        
        Args:
            email_type: The type of email to get template for
            
        Returns:
            EmailTemplate: The appropriate template
            
        NOTE: Always returns a template (defaults to GENERAL if type not found)
        """
        return self.templates.get(email_type, self.templates[EmailType.GENERAL])
    
    def get_template_guidance(self, email_type: EmailType) -> str:
        """
        Get formatted guidance string for LLM prompt.
        
        This formats the template into instructions the LLM can follow.
        
        Args:
            email_type: The type of email
            
        Returns:
            str: Formatted guidance for the LLM
        """
        template = self.get_template(email_type)
        
        guidance = f"""
EMAIL TYPE: {template.name}

STRUCTURE TO FOLLOW:
{template.structure}

TONE GUIDANCE:
{template.tone_guidance}

KEY ELEMENTS TO INCLUDE:
{chr(10).join(f'- {element}' for element in template.key_elements)}
"""
        
        if template.examples:
            guidance += f"""
PATTERN EXAMPLES:
{template.examples}
"""
        
        return guidance


# USAGE EXAMPLE (for future reference):
# library = EmailTemplateLibrary()
# template = library.get_template(EmailType.FOLLOW_UP)
# guidance = library.get_template_guidance(EmailType.FOLLOW_UP)
