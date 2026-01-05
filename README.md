# 📧 EmailAgentCore v2.0

> AI-powered professional email generation with advanced personalization, tone control, and quality validation.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![OpenAI API](https://img.shields.io/badge/OpenAI-API-green.svg)](https://openai.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🎯 What is EmailAgentCore?

EmailAgentCore is an intelligent email generation system that helps you write professional, personalized emails in seconds. It uses advanced AI with custom tone control, recipient profiling, and quality validation to ensure every email sounds authentic and achieves its purpose.

### ✨ Key Features

- 🎭 **10 Tone Presets** - From Executive to Apologetic, optimized for every scenario
- 📊 **Quality Scoring** - Real-time validation with actionable improvement suggestions
- 👥 **Recipient Profiling** - Remember preferences and past interactions
- 📈 **Performance Analytics** - Track what works and optimize over time
- 🔄 **Multiple Variations** - Generate 3 options, compare, and choose the best
- 🎨 **Smart Classification** - Automatically detects email type and applies best practices
- 📝 **Template Library** - Professional structures for 14 common email types
- ⚡ **Three Modes** - Simple, Advanced, and Analytics for different needs

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation

```bash
# 1. Clone or download the project
cd EmailAgentCore

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Set up your API key
# Create .env file with:
echo 'OPENAI_API_KEY="your-key-here"' > .env
```

### First Run

```bash
python main_enhanced.py
```

Choose your mode:

1. **Simple Mode** - Quick email generation
2. **Advanced Mode** - Full features (variations, profiling, scoring)
3. **Analytics Mode** - View performance insights

---

## 📖 Documentation

- **[Quick Start Guide](QUICKSTART.md)** - Get up and running in 30 seconds
- **[Technical Documentation](ENHANCEMENTS.md)** - Deep dive into features and architecture
- **Inline Documentation** - Every module has detailed comments and usage examples

---

## 💡 Usage Examples

### Generate a Quick Email

```bash
python main_enhanced.py
# Select: 1 (Simple Mode)
# Enter: "follow up on the Q1 proposal I sent last week"
# Press Enter twice
# Done!
```

### Generate with Tone Control

```bash
python main_enhanced.py
# Select: 2 (Advanced Mode)
# Choose tone preset: 2 (Executive - direct & efficient)
# Generate 3 variations and compare quality scores
```

### Track Performance

```bash
python main_enhanced.py
# Select: 3 (Analytics Mode)
# View response rates, optimal tone settings, best email types
```

---

## 🏗️ Project Structure

```
EmailAgentCore/
├── agent/                          # Core modules
│   ├── email_agent.py             # Main agent with OpenAI integration
│   ├── email_classifier.py        # Email type detection (14 types)
│   ├── email_templates.py         # Professional templates library
│   ├── tone_adjuster.py           # 10 tone presets + custom control
│   ├── recipient_profiling.py     # Store recipient preferences
│   ├── quality_validator.py       # Quality scoring & validation
│   ├── email_history.py           # Performance tracking
│   └── persona.py                 # Your business persona
│
├── config/
│   └── persona_config.yaml        # Your identity & style (customize this!)
│
├── data/                           # Auto-created
│   ├── recipient_profiles.json    # Recipient data (gitignored)
│   └── email_history.json         # Email history (gitignored)
│
├── main_enhanced.py                # Main application
├── requirements.txt                # Dependencies
├── .env                            # API keys (gitignored)
├── README.md                       # This file
├── QUICKSTART.md                   # User guide
└── ENHANCEMENTS.md                 # Technical docs
```

---

## 🎨 Tone Presets

### Professional & Business

- **Default** - Balanced for most situations
- **Executive** - Direct & efficient (C-level executives)
- **Client** - Relationship-focused (external clients)
- **Formal** - Traditional business (legal, official)

### Collaborative & Friendly

- **Colleague** - Friendly & collaborative (team members)
- **Friendly** - Warm & approachable (known contacts)

### Specific Scenarios

- **Cold Outreach** - Professional but engaging (first contact)
- **Urgent** - Clear & action-focused (time-sensitive)
- **Apologetic** - Empathetic & sincere (addressing issues)
- **Follow-up** - Persistent but polite (checking in)

---

## ⚙️ Configuration

### Customize Your Persona

Edit `config/persona_config.yaml` to match your:

- Business information
- Communication style
- Brand voice
- Signature
- Context-specific preferences

The file is fully commented with examples and best practices.

### Environment Variables

```bash
# .env file
OPENAI_API_KEY="your-openai-api-key"
```

---

## 📊 Quality Validation

Every email is automatically scored across 6 dimensions:

- ✅ **Professional Language** - No AI clichés or generic phrases
- ✅ **Structure** - Proper greeting, body, call-to-action, closing
- ✅ **Length** - Appropriate for context (not too long/short)
- ✅ **Clarity** - Clear purpose and next steps
- ✅ **Tone Consistency** - Matches selected tone throughout
- ✅ **No Red Flags** - No emoji, caps, unprofessional elements

**Target Score:** 0.7+ for professional emails

---

## 💾 Data Storage

All data is stored **locally on your machine**:

- `data/recipient_profiles.json` - Recipient preferences and history
- `data/email_history.json` - Sent emails and performance metrics

**Privacy:** Nothing is sent anywhere except to OpenAI API for email generation. Your data stays with you.

**Backup:** Simply copy the `data/` folder to backup your profiles and history.

---

## 🔧 Advanced Features

### Recipient Profiling

Build profiles for frequent contacts:

- Communication preferences
- Past topics discussed
- Response patterns
- Optimal tone settings

### Performance Analytics

Track and optimize:

- Response rates by email type
- Best performing tone settings
- Optimal sending patterns
- Quality score trends

### Multiple Variations

Generate 3 versions of the same email:

- **Balanced** - Standard approach
- **Formal** - More professional
- **Warm** - More personable

Compare quality scores and choose the best fit.

---

## 🎓 Best Practices

1. **Start Simple** - Use Simple Mode until comfortable
2. **Customize Persona** - Update `persona_config.yaml` with your real info
3. **Build Profiles** - Add your 5-10 most important contacts
4. **Track Outcomes** - Log important emails to learn what works
5. **Review Analytics** - Check weekly to identify patterns
6. **Use Variations** - Generate multiple options for high-stakes emails
7. **Check Quality** - Aim for 0.7+ scores, review flagged issues

---

## 🤝 Contributing

This is a personal project, but suggestions and improvements are welcome!

### Areas for Enhancement

- [ ] Multi-language support
- [ ] Integration with email clients (Gmail, Outlook)
- [ ] Machine learning for tone optimization
- [ ] Email thread analysis
- [ ] Advanced RAG for company knowledge
- [ ] Browser extension

---

## 📄 License

MIT License - feel free to use and modify for your needs.

---

## 🙏 Acknowledgments

Built with:

- [OpenAI API](https://openai.com/) - GPT-4 for email generation
- [Python](https://www.python.org/) - Core language
- [PyYAML](https://pyyaml.org/) - Configuration management

---

## 📞 Support

- **Documentation:** Check [QUICKSTART.md](QUICKSTART.md) and [ENHANCEMENTS.md](ENHANCEMENTS.md)
- **Code Comments:** Every module includes detailed usage examples
- **Issues:** Review error messages - they include helpful context

---

## 🚀 What's Next?

1. Run `python main_enhanced.py` and explore the three modes
2. Customize `config/persona_config.yaml` with your information
3. Try generating emails with different tone presets
4. Build profiles for your frequent contacts
5. Track outcomes and review analytics weekly

**Happy Emailing! 📧**

---

**Made with ❤️ by Chalindu Yohan A. Fernando | Amor Developers (Pvt) Ltd.**
