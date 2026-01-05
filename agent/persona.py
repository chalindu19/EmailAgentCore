import yaml

class EmailPersona:
    def __init__(self, config_path: str):
        with open(config_path, "r") as f:
            config = yaml.safe_load(f)
            self.data = config.get('persona', {})
            self.business_profile = config.get('business_profile', '')
            self.tone_of_voice = config.get('tone_of_voice', {})
            self.communication_guidelines = config.get('communication_guidelines', {})

    def summary(self) -> str:
        formatting = self.communication_guidelines.get('formatting', {})
        if isinstance(formatting, dict):
            formatting_str = f"{formatting.get('greeting', '')}, {formatting.get('paragraphs', '')}, {formatting.get('closing', '')}"
        else:
            formatting_str = str(formatting)
        
        return f"""
Name: {self.data.get('name', 'Unknown')}
Role: {self.data.get('role', 'Unknown')}

Business Context:
{self.business_profile}

Tone:
Primary: {self.tone_of_voice.get('primary', 'Professional')}
Secondary: {self.tone_of_voice.get('secondary', 'Friendly')}

Rules:
- Language must be {", ".join(self.communication_guidelines.get('language', []))}
- Avoid {", ".join(self.communication_guidelines.get('avoid', []))}
- Formatting: {formatting_str}
"""
