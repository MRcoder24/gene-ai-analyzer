# Push to GitHub - Quick Guide

## Step 1: Create GitHub Repository

1. Go to: https://github.com/new
2. Repository name: `gene-ai-analyzer` (or any name you like)
3. Description: "AI-powered gene expression analysis tool for cancer risk assessment"
4. Make it **Public** (for free GitHub Pages hosting)
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click **"Create repository"**

## Step 2: Push Your Code

After creating the repository, GitHub will show you commands. Use these:

```bash
# Add the remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/gene-ai-analyzer.git

# Rename branch to main (GitHub uses 'main' by default)
git branch -M main

# Push your code
git push -u origin main
```

## Step 3: Enable GitHub Pages (Optional)

1. Go to your repository on GitHub
2. Click **Settings** → **Pages**
3. Under "Source", select **"Deploy from a branch"**
4. Branch: **"main"**, Folder: **"/ (root)"**
5. Click **Save**
6. Wait 1-2 minutes

Your site will be live at:
```
https://YOUR_USERNAME.github.io/gene-ai-analyzer/
```

## Quick Commands (Copy & Paste)

Replace `YOUR_USERNAME` with your actual GitHub username:

```bash
git remote add origin https://github.com/YOUR_USERNAME/gene-ai-analyzer.git
git branch -M main
git push -u origin main
```

## Troubleshooting

### "Repository not found"
- Make sure you created the repository on GitHub first
- Check that the repository name matches exactly
- Verify your GitHub username is correct

### "Authentication failed"
- GitHub no longer accepts passwords for git operations
- Use a Personal Access Token instead:
  1. Go to: https://github.com/settings/tokens
  2. Generate new token (classic)
  3. Select `repo` scope
  4. Copy token and use it as password when pushing

### "Branch 'main' already exists"
- Your local branch is `master`, GitHub uses `main`
- Run: `git branch -M main` to rename it

---

**Need help?** Check GitHub's guide: https://docs.github.com/en/get-started/quickstart/create-a-repo

