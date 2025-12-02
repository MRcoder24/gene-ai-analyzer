# How to Host Your Gene-AI Application

## Option 1: GitHub Pages (Recommended - Free & Easy)

### Steps:

1. **Create a GitHub account** (if you don't have one): https://github.com

2. **Create a new repository on GitHub:**
   - Go to https://github.com/new
   - Name it: `gene-ai-analyzer` (or any name you like)
   - Make it **Public** (required for free GitHub Pages)
   - Click "Create repository"

3. **Push your code to GitHub:**
   ```bash
   git add .
   git commit -m "Initial commit - Gene-AI Cancer Risk Analyzer"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/gene-ai-analyzer.git
   git push -u origin main
   ```
   (Replace YOUR_USERNAME with your GitHub username)

4. **Enable GitHub Pages:**
   - Go to your repository on GitHub
   - Click on "Settings" tab
   - Scroll down to "Pages" section
   - Under "Source", select "Deploy from a branch"
   - Select "main" branch and "/ (root)" folder
   - Click "Save"
   - Wait 1-2 minutes for deployment

5. **Your site will be live at:**
   ```
   https://YOUR_USERNAME.github.io/gene-ai-analyzer/
   ```

---

## Option 2: Netlify Drop (Easiest - No Account Needed)

### Steps:

1. **Go to Netlify Drop:**
   - Visit: https://app.netlify.com/drop

2. **Drag and drop your folder:**
   - Simply drag the entire folder containing `index.html` to the Netlify Drop page
   - Wait for upload and deployment (takes ~30 seconds)

3. **Get your link:**
   - Netlify will give you a random URL like: `https://random-name-123.netlify.app`
   - You can rename it to something better in settings

**Note:** With Netlify Drop (free tier), the site stays up as long as it's accessed regularly.

---

## Option 3: Vercel (Free & Fast)

### Steps:

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Deploy:**
   ```bash
   cd "C:\Users\ratna\Downloads\New folder (2)"
   vercel
   ```
   - Follow the prompts
   - Choose default settings
   - Your site will be deployed instantly

3. **Your site will be live at:**
   ```
   https://your-project-name.vercel.app
   ```

---

## Option 4: Surge.sh (Simple Command-Line)

### Steps:

1. **Install Surge:**
   ```bash
   npm install -g surge
   ```

2. **Deploy:**
   ```bash
   cd "C:\Users\ratna\Downloads\New folder (2)"
   surge
   ```
   - Follow prompts to create account
   - Choose a domain name
   - Your site will be live instantly

---

## Quick Start (GitHub Pages - Recommended)

Run these commands in your terminal:

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Deploy Gene-AI Analyzer"

# Create repository on GitHub first, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

Then enable GitHub Pages in repository settings!

---

## Notes:

- **GitHub Pages** is completely free and permanent
- **Netlify Drop** is easiest but requires account for permanent hosting
- **Vercel** is great for automatic deployments
- All options are free for personal use

Choose the option that works best for you!

