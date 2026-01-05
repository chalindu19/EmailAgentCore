# EmailAgentCore v2.0 - Quick Start Guide

## ⚡ Quick Start (30 seconds)

```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Run the enhanced version
python main_enhanced.py

# 3. Choose mode:
#    - Press 1 for Simple Mode (quick generation)
#    - Press 2 for Advanced Mode (all features)
#    - Press 3 for Analytics Mode (view insights)
```

## 🆕 What's New in v2.0?

### Three Powerful Modes in One Interface!

Run `python main_enhanced.py` and choose your preferred mode:

- **Simple Mode**: Quick email generation
- **Advanced Mode**: Full features
- **Analytics Mode**: Performance insights

### Advanced Features Available

1. **Automatic Email Type Detection**

   - System detects if it's a follow-up, introduction, request, etc.
   - Applies specialized templates automatically

2. **Multiple Email Variations**

   - Generate 3 different versions
   - See quality scores for each
   - Choose the best one

3. **Tone Control**

   - 10 presets: Default, Executive, Client, Formal, Colleague, Friendly, Cold Outreach, Urgent, Apologetic, Follow-up
   - Adjust formality, warmth, and directness
   - Context-specific tone optimization

4. **Recipient Profiling**

   - Store recipient preferences
   - Remember past interactions
   - Personalize future emails automatically

5. **Quality Validation**

   - Automatic scoring (0-1 scale)
   - Identifies issues (AI-sounding phrases, structure problems)
   - Gives improvement suggestions

6. **Performance Tracking**
   - Track response rates
   - See what works best
   - Data-driven improvements

## 📋 Usage Examples

### Example 1: Quick Email (Simple Mode)

```
1. Run: python main_enhanced.py
2. Select: 1 (Simple Mode)
3. Enter idea: "follow up on the proposal I sent last week about the Q1 project"
4. Press Enter twice
5. Get your email!
```

### Example 2: Multiple Variations (Advanced Mode)

```
1. Run: python main_enhanced.py
2. Select: 2 (Advanced Mode)
3. Enter idea: "request a meeting with the CTO to discuss our platform"
4. Would you like to use recipient profiling? n
5. Would you like to customize the tone? n
6. Generate multiple variations? y
7. View 3 versions with quality scores
8. Select: 1 (choose the best one)
9. Log to history? y
```

### Example 3: With Recipient Profile (Advanced Mode)

```
1. Run: python main_enhanced.py
2. Select: 2 (Advanced Mode)
3. Enter idea: "thank Sarah for the referral"
4. Would you like to use recipient profiling? y
5. Enter recipient's email: sarah@company.com
6. System checks if profile exists
7. Email is personalized based on past interactions
```

### Example 4: View Analytics

```
1. Run: python main_enhanced.py
2. Select: 3 (Analytics Mode)
3. View:
   - Total emails sent
   - Response rates
   - Average quality scores
   - Best performing email types
   - Optimal tone settings
```

## 🎯 Common Scenarios

### Scenario 1: Important Client Email

**Use Advanced Mode with variations**

- Generates 3 options (balanced, formal, warm)
- Compare quality scores
- Choose the one that fits best
- Add to history for tracking

### Scenario 2: Quick Team Update

**Use Simple Mode**

- Fast generation
- No configuration needed
- Still high quality

### Scenario 3: Following Up with Known Contact

**Use Advanced Mode with profiling**

- System remembers past interactions
- Adjusts tone based on relationship
- References previous topics

### Scenario 4: Improving Your Email Game

**Use Analytics Mode regularly**

- See what email types get best responses
- Learn optimal tone settings
- Track improvement over time

## 🔧 Tips & Tricks

### Tip 1: Build Profiles Gradually

- Start with simple mode
- When you email someone repeatedly, add them to profiles
- Future emails will be better personalized

### Tip 2: Use Variations for High-Stakes Emails

- Generate 3 options for important emails
- Compare quality scores
- Mix elements from different versions

### Tip 3: Track Outcomes

- When recipient responds, update the history
- Mark if your goal was achieved
- System learns what works

### Tip 4: Check Quality Scores

- Aim for 0.7+ overall score
- Review flagged issues
- Apply suggestions before sending

### Tip 5: Use Tone Presets

**Professional & Business:**

- Default: Balanced for most situations
- Executive: For busy C-level people (formal, direct)
- Client: For building relationships (professional, warm)
- Formal: For official communications (traditional, structured)

**Collaborative & Friendly:**

- Colleague: For team members (friendly, direct)
- Friendly: For known contacts (warm, approachable)

**Specific Scenarios:**

- Cold Outreach: First contact, sales (professional, engaging)
- Urgent: Time-sensitive matters (clear, action-focused)
- Apologetic: Addressing issues (empathetic, sincere)
- Follow-up: Checking in (persistent but polite)

## 🚨 Common Questions

### Q: Can I use a simple workflow?

**A:** Yes! Run `python main_enhanced.py` and select Simple Mode (option 1).

### Q: Do I have to use all the new features?

**A:** No! They're all optional. Simple mode is still available.

### Q: Where is my data stored?

**A:**

- Recipient profiles: `data/recipient_profiles.json`
- Email history: `data/email_history.json`
- Both files are created automatically when needed

### Q: Is my data private?

**A:**

- All data is stored locally on your machine
- Only you have access
- No data is sent anywhere except OpenAI for generation
- Consider encrypting sensitive data in production

### Q: Can I backup my profiles and history?

**A:** Yes! Just copy the `data/` folder. All data is in JSON files.

### Q: What if I don't want to track history?

**A:** Just say "n" when asked "Log this email to history?"

### Q: How do I delete a recipient profile?

**A:** Currently manual: edit `data/recipient_profiles.json` or use the Python API:

```python
from agent.recipient_profiling import RecipientProfileManager
manager = RecipientProfileManager()
manager.delete_profile("email@example.com")
```

## 📊 Understanding Quality Scores

### Score Ranges

- **0.9 - 1.0**: Excellent - Professional and polished
- **0.7 - 0.9**: Good - Minor improvements possible
- **0.5 - 0.7**: Acceptable - Has some issues
- **Below 0.5**: Needs work - Significant problems

### What Gets Checked

- ✅ Professional language
- ✅ Clear structure (greeting, body, closing)
- ✅ Appropriate length
- ✅ Clear call-to-action
- ✅ Consistent tone
- ❌ AI-sounding phrases ("I hope this finds you well")
- ❌ Unprofessional elements (emoji, ALL CAPS, "pls")
- ❌ Vague language ("soon", "stuff")

## 🎓 Learning Path

### Week 1: Familiarization

- Use Simple Mode for quick emails
- Try Advanced Mode once or twice
- Generate variations to see differences

### Week 2: Profile Building

- Add 2-3 frequent contacts to profiles
- Note their preferences
- See how it improves emails

### Week 3: Optimization

- Check analytics
- See which email types work best
- Adjust your approach based on data

### Week 4: Mastery

- Use profiles for all important contacts
- Track outcomes consistently
- Apply best practices from analytics

## 🔄 Workflow Recommendations

### For Daily Quick Emails

```
Simple Mode → Generate → Send
```

### For Important Emails

```
Advanced Mode → Add recipient → Generate variations →
Compare scores → Select best → Log history → Send
```

### For Regular Contacts

```
Advanced Mode → Use profile → Customize tone →
Generate → Log history → Send → Update outcome later
```

### Weekly Review

```
Analytics Mode → Review stats → Identify patterns →
Adjust approach
```

## 🎉 Success Tips

1. **Start Simple**: Don't feel overwhelmed. Use Simple Mode first.

2. **Add Features Gradually**: Try one new feature at a time.

3. **Focus on Key Contacts**: Profile your 5-10 most important contacts first.

4. **Track What Matters**: Only track outcomes for important emails.

5. **Review Regularly**: Check analytics weekly to improve.

6. **Quality Over Quantity**: Better to send 5 great tracked emails than 20 untracked ones.

## 📞 Need Help?

- Check `ENHANCEMENTS.md` for detailed documentation
- Review code comments for technical details
- All modules include usage examples
- Look for `# USAGE EXAMPLE:` in the code

## 🚀 Next Steps

1. ✅ You're already set up!
2. Try Simple Mode first: `python main_enhanced.py` → Option 1
3. When comfortable, explore Advanced Mode: Option 2
4. After a few days, check Analytics: Option 3
5. Gradually build profiles for frequent contacts
6. Review analytics weekly and adjust

---

**Remember:** You can always use Simple Mode (option 1) for quick emails. All advanced features are optional!

**Happy Emailing! 📧**
