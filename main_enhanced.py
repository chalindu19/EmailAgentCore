"""
Enhanced EmailAgentCore - Main Application
===========================================
Purpose: Interactive email generation with advanced features.

FEATURES:
- Automatic email type classification
- Multiple tone presets
- Quality validation
- Recipient profiling (optional)
- Email history tracking
- Multi-version generation

Author: EmailAgentCore Team
Last Updated: January 5, 2026
"""

import os
from dotenv import load_dotenv

from agent.persona import EmailPersona
from agent.email_agent import ProfessionalEmailAgent
from agent.tone_adjuster import ToneAdjuster, ToneSettings
from agent.recipient_profiling import RecipientProfileManager
from agent.email_history import EmailHistoryManager
from agent.quality_validator import EmailQualityValidator
from agent.email_classifier import EmailClassifier

load_dotenv()


def print_separator(char="-", length=70):
    """Print a visual separator"""
    print(char * length)


def get_multiline_input(prompt: str) -> str:
    """
    Get multi-line input from user.
    
    Args:
        prompt: Prompt to display
        
    Returns:
        str: Combined multi-line input
    """
    print(f"\n{prompt}")
    print("(Press Enter twice or type 'DONE' on a new line to finish)")
    
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "DONE" or (line == "" and lines and lines[-1] == ""):
            break
        lines.append(line)
    
    # Remove trailing empty line if exists
    if lines and lines[-1] == "":
        lines.pop()
    
    return "\n".join(lines)


def get_yes_no(prompt: str, default: bool = True) -> bool:
    """Get yes/no input from user"""
    default_str = "Y/n" if default else "y/N"
    response = input(f"{prompt} [{default_str}]: ").strip().lower()
    
    if not response:
        return default
    
    return response in ['y', 'yes']


def select_tone_preset() -> ToneSettings:
    """Let user select a tone preset or use default"""
    print("\n📊 Tone Preset Options:")
    print("\n👔 Professional & Business:")
    print("  1. Default - Balanced professional (works for most situations)")
    print("  2. Executive - Direct & efficient (C-level, busy stakeholders)")
    print("  3. Client - Relationship-focused (external clients, partners)")
    print("  4. Formal - Traditional business (legal, official communications)")
    
    print("\n🤝 Collaborative & Friendly:")
    print("  5. Colleague - Friendly & collaborative (team members, peers)")
    print("  6. Friendly - Warm & approachable (known contacts)")
    
    print("\n🎯 Specific Scenarios:")
    print("  7. Cold Outreach - Professional but engaging (first contact)")
    print("  8. Urgent - Clear & action-focused (time-sensitive)")
    print("  9. Apologetic - Empathetic & sincere (addressing issues)")
    print(" 10. Follow-up - Persistent but polite (checking in)")
    
    choice = input("\nSelect tone preset (1-10, or press Enter for default): ").strip()
    
    tone_adjuster = ToneAdjuster()
    
    presets = {
        "1": "default",
        "2": "executive",
        "3": "client",
        "4": "formal",
        "5": "colleague",
        "6": "friendly",
        "7": "cold_outreach",
        "8": "urgent",
        "9": "apologetic",
        "10": "follow_up"
    }
    
    preset_name = presets.get(choice, "default")
    selected_preset = tone_adjuster.get_preset(preset_name)
    
    # Show what was selected
    preset_names = {
        "default": "Default (Balanced)",
        "executive": "Executive (Direct & Efficient)",
        "client": "Client (Relationship-focused)",
        "formal": "Formal (Traditional Business)",
        "colleague": "Colleague (Collaborative)",
        "friendly": "Friendly (Warm & Approachable)",
        "cold_outreach": "Cold Outreach (Professional)",
        "urgent": "Urgent (Action-focused)",
        "apologetic": "Apologetic (Empathetic)",
        "follow_up": "Follow-up (Persistent & Polite)"
    }
    
    print(f"✓ Selected: {preset_names.get(preset_name, 'Default')}")
    return selected_preset


def simple_mode():
    """
    SIMPLE MODE: Quick email generation (backward compatible).
    
    This mode maintains the original simple interface.
    """
    print("\n" + "=" * 70)
    print("SIMPLE MODE - Quick Email Generation")
    print("=" * 70)
    
    # Initialize core components
    persona = EmailPersona("config/persona_config.yaml")
    persona_summary = persona.summary()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key is None:
        raise ValueError("OPENAI_API_KEY environment variable is not set")
    
    agent = ProfessionalEmailAgent(
        api_key=api_key,
        persona_summary=persona_summary
    )
    
    # Get email idea
    idea = get_multiline_input("Enter the email idea:")
    
    if not idea.strip():
        print("No idea provided. Exiting.")
        return
    
    print("\n⏳ Generating email...")
    print_separator()
    
    # Generate email
    email = agent.generate_email(idea)
    
    print("\n--- GENERATED EMAIL ---\n")
    print(email)
    print_separator()


def advanced_mode():
    """
    ADVANCED MODE: Full-featured email generation with all optimizations.
    
    Features:
    - Email type detection
    - Tone customization
    - Recipient profiling
    - Quality validation
    - Multiple variations
    - History tracking
    """
    print("\n" + "=" * 70)
    print("ADVANCED MODE - Full-Featured Email Generation")
    print("=" * 70)
    
    # Initialize all components
    persona = EmailPersona("config/persona_config.yaml")
    persona_summary = persona.summary()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key is None:
        raise ValueError("OPENAI_API_KEY environment variable is not set")
    
    agent = ProfessionalEmailAgent(
        api_key=api_key,
        persona_summary=persona_summary
    )
    
    classifier = EmailClassifier()
    validator = EmailQualityValidator()
    profile_manager = RecipientProfileManager()
    history_manager = EmailHistoryManager()
    
    # Get email idea
    idea = get_multiline_input("Enter the email idea:")
    
    if not idea.strip():
        print("No idea provided. Exiting.")
        return
    
    # Classify email type
    email_type = classifier.classify(idea)
    print(f"\n📋 Detected email type: {email_type.value}")
    
    # Ask for recipient (optional)
    recipient_email = None
    recipient_context = None
    
    if get_yes_no("\nWould you like to use recipient profiling?", default=False):
        recipient_email = input("Enter recipient's email: ").strip()
        
        if recipient_email:
            profile = profile_manager.get_or_create_profile(recipient_email)
            recipient_context = profile_manager.get_context_summary(recipient_email)
            
            if profile.total_emails == 0:
                print(f"ℹ️  New recipient. You can add details later.")
            else:
                print(f"✓ Found profile: {profile.total_emails} previous emails")
    
    # Select tone
    tone_settings = None
    if get_yes_no("\nWould you like to customize the tone?", default=False):
        tone_settings = select_tone_preset()
    
    # Ask for variations or single email
    generate_variations = get_yes_no("\nGenerate multiple variations to choose from?", default=False)
    
    print("\n⏳ Generating email(s)...")
    print_separator()
    
    if generate_variations:
        # Generate multiple variations
        variations = agent.generate_email_variations(
            idea=idea,
            count=3,
            recipient_context=recipient_context
        )
        
        print("\n📧 GENERATED EMAIL VARIATIONS")
        print_separator()
        
        for idx, (email, quality_score, description) in enumerate(variations, 1):
            print(f"\n### VARIATION {idx}: {description}")
            print(f"Quality Score: {quality_score.overall:.2f}/1.00")
            print_separator("=")
            print(email)
            print_separator("-")
            
            if quality_score.issues:
                print("\n⚠️  Issues detected:")
                for issue in quality_score.issues:
                    print(f"  - {issue}")
        
        # Let user choose
        choice = input("\nSelect variation to use (1-3, or 0 to cancel): ").strip()
        
        if choice in ['1', '2', '3']:
            selected_email, selected_score, selected_desc = variations[int(choice) - 1]
            print(f"\n✓ Selected: Variation {choice} ({selected_desc})")
            final_email = selected_email
            final_quality = selected_score
        else:
            print("Cancelled.")
            return
    else:
        # Generate single email
        final_email = agent.generate_email(
            idea=idea,
            tone_settings=tone_settings,
            recipient_context=recipient_context
        )
        
        # Validate quality
        final_quality = validator.validate(final_email)
        
        print("\n📧 GENERATED EMAIL")
        print_separator("=")
        print(final_email)
        print_separator("-")
        
        print(f"\nQuality Score: {final_quality.overall:.2f}/1.00")
        
        if final_quality.issues:
            print("\n⚠️  Issues detected:")
            for issue in final_quality.issues:
                print(f"  - {issue}")
        
        if final_quality.suggestions:
            print("\n💡 Suggestions:")
            for suggestion in final_quality.suggestions:
                print(f"  - {suggestion}")
    
    # Ask to log to history
    if get_yes_no("\nLog this email to history?", default=True):
        word_count = len(final_email.split())
        subject_match = final_email.split('\n')[0] if 'Subject:' in final_email else None
        
        entry = history_manager.log_email(
            recipient_email=recipient_email or "unknown@example.com",
            email_type=email_type.value,
            subject=subject_match,
            word_count=word_count,
            tone_formality=tone_settings.formality if tone_settings else 0.7,
            tone_warmth=tone_settings.warmth if tone_settings else 0.6,
            tone_directness=tone_settings.directness if tone_settings else 0.8,
            quality_score=final_quality.overall
        )
        
        print(f"✓ Logged to history (ID: {entry.id})")
        
        # Update recipient profile
        if recipient_email and recipient_email != "unknown@example.com":
            profile = profile_manager.get_profile(recipient_email)
            if profile:
                profile.update_contact()
                # Could extract topic here with more sophisticated analysis
                profile_manager._save_profiles()
                print(f"✓ Updated recipient profile")
    
    print_separator("=")
    print("✅ Complete!")


def analytics_mode():
    """
    ANALYTICS MODE: View email history and performance insights.
    """
    print("\n" + "=" * 70)
    print("ANALYTICS MODE - Email Performance Insights")
    print("=" * 70)
    
    history_manager = EmailHistoryManager()
    
    print(history_manager.get_history_summary())
    
    # Show best practices if enough data
    best_practices = history_manager.get_best_practices()
    
    if "message" not in best_practices:
        print("\n📊 BEST PRACTICES (Based on Successful Emails)")
        print_separator()
        print(f"\nOptimal Tone Settings:")
        settings = best_practices['optimal_tone_settings']
        print(f"  Formality: {settings['formality']}")
        print(f"  Warmth: {settings['warmth']}")
        print(f"  Directness: {settings['directness']}")
        print(f"\nOptimal Word Count: ~{best_practices['optimal_word_count']} words")
        
        if best_practices.get('most_successful_email_types'):
            print(f"\nMost Successful Email Types:")
            for email_type in best_practices['most_successful_email_types']:
                print(f"  - {email_type}")
        
        print(f"\n(Based on {best_practices['sample_count']} successful emails)")
    
    print_separator("=")


def main():
    """Main entry point with mode selection"""
    
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                     EmailAgentCore v2.0                           ║
║              Professional Email Generation System                 ║
╚═══════════════════════════════════════════════════════════════════╝
    """)
    
    print("Select Mode:")
    print("1. Simple Mode (Quick generation, original interface)")
    print("2. Advanced Mode (All features: profiling, variations, analytics)")
    print("3. Analytics Mode (View email history and insights)")
    print("4. Exit")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    try:
        if choice == "1":
            simple_mode()
        elif choice == "2":
            advanced_mode()
        elif choice == "3":
            analytics_mode()
        elif choice == "4":
            print("Goodbye!")
            return
        else:
            print("Invalid choice. Exiting.")
            return
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
