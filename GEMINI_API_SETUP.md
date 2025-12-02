# Google Gemini API Setup Guide

## Quick Setup (2 minutes)

### Step 1: Get Your Free API Key

1. **Go to Google AI Studio:**
   - Visit: https://aistudio.google.com/app/apikey
   - Sign in with your Google account

2. **Create API Key:**
   - Click "Create API Key"
   - Select "Create API key in new project" (or choose existing project)
   - Copy your API key (it looks like: `AIzaSy...`)

### Step 2: Add API Key to the Application

1. **Open the Chatbot page** in the application
2. **Find the "Google Gemini API Configuration" section** at the top
3. **Paste your API key** into the input field
4. **Click "Save Key"**
5. **Done!** The chatbot will now use AI-powered responses

---

## Features Enabled with Gemini API

✅ **Intelligent Conversations** - Natural language understanding  
✅ **Context-Aware Responses** - Remembers conversation context  
✅ **Better Explanations** - Detailed answers about gene expression, ML models, etc.  
✅ **Multilingual Support** - Can answer in multiple languages  
✅ **Educational Content** - Explains complex concepts clearly  

---

## Without API Key (Fallback Mode)

The chatbot still works without an API key, but with:
- Pre-defined responses to common questions
- Limited conversation capabilities
- No context memory

---

## API Key Security

- ✅ Your API key is stored **locally** in your browser (localStorage)
- ✅ It's **never sent** to any server except Google's API
- ✅ You can **clear it anytime** using the "Clear" button
- ✅ The key is **masked** in the input field for security

---

## Free Tier Limits

Google Gemini API free tier includes:
- **15 requests per minute**
- **1,500 requests per day**
- **32,000 tokens per minute**

This is more than enough for personal/educational use!

---

## Troubleshooting

### "API key is invalid" error
- Make sure you copied the entire key (starts with `AIzaSy`)
- Check that there are no extra spaces
- Verify the key is active in Google AI Studio

### "API error: 429" (Too many requests)
- You've exceeded the rate limit
- Wait a minute and try again
- Consider upgrading to a paid plan if needed

### Chatbot not responding
- Check your internet connection
- Verify the API key is saved correctly
- Try clearing and re-entering the API key

---

## Need Help?

- **Google AI Studio:** https://aistudio.google.com/
- **Gemini API Docs:** https://ai.google.dev/docs
- **API Status:** https://status.cloud.google.com/

---

## Important Notes

⚠️ **Never share your API key publicly**  
⚠️ **Don't commit API keys to version control**  
⚠️ **The API key in this app is stored client-side only**  
✅ **For production, consider using environment variables or a backend**

