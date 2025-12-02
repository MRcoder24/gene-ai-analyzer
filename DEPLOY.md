# Quick Deployment Guide

## 🚀 Option 1: Netlify Drop (EASIEST - 2 minutes)

1. **Go to:** https://app.netlify.com/drop
2. **Drag and drop** this entire folder onto the page
3. **Wait ~30 seconds** - your site will be live!
4. **Get your URL** - Netlify will give you a link like `https://random-name-123.netlify.app`

**That's it!** No account needed for initial deployment.

---

## 🌐 Option 2: GitHub Pages (PERMANENT - 5 minutes)

### Step 1: Commit your code
```bash
git add .
git commit -m "Deploy Gene-AI Analyzer"
```

### Step 2: Create GitHub repository
1. Go to https://github.com/new
2. Name it: `gene-ai-analyzer` (or any name)
3. Make it **Public**
4. Click "Create repository"

### Step 3: Push to GitHub
```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/gene-ai-analyzer.git
git push -u origin main
```
(Replace `YOUR_USERNAME` with your GitHub username)

### Step 4: Enable GitHub Pages
1. Go to your repository on GitHub
2. Click **Settings** → **Pages**
3. Under "Source", select **"Deploy from a branch"**
4. Select **"main"** branch and **"/ (root)"** folder
5. Click **Save**
6. Wait 1-2 minutes

### Step 5: Your site is live!
```
https://YOUR_USERNAME.github.io/gene-ai-analyzer/
```

---

## ⚡ Option 3: Vercel (FAST - 3 minutes)

### Prerequisites: Install Node.js from https://nodejs.org

Then run:
```bash
npm install -g vercel
vercel
```

Follow the prompts - your site will be live instantly!

---

## 📝 Notes

- **Netlify Drop**: Easiest, no account needed initially
- **GitHub Pages**: Free forever, permanent hosting
- **Vercel**: Fast, automatic deployments
- All options are **completely free** for personal use

**Recommended:** Start with Netlify Drop for instant deployment, then move to GitHub Pages for permanent hosting.

