# PowerShell script to push to GitHub
# Run this script: .\push-to-github.ps1

Write-Host "`n=== Push to GitHub ===" -ForegroundColor Green
Write-Host ""

# Get GitHub username
$username = Read-Host "Enter your GitHub username"

# Get repository name
$repoName = Read-Host "Enter repository name (or press Enter for 'gene-ai-analyzer')"
if ([string]::IsNullOrWhiteSpace($repoName)) {
    $repoName = "gene-ai-analyzer"
}

Write-Host "`nRepository URL: https://github.com/$username/$repoName" -ForegroundColor Cyan
Write-Host ""

# Check if repository exists
$confirm = Read-Host "Have you created this repository on GitHub? (y/n)"
if ($confirm -ne "y" -and $confirm -ne "Y") {
    Write-Host "`nPlease create the repository first:" -ForegroundColor Yellow
    Write-Host "1. Go to: https://github.com/new" -ForegroundColor White
    Write-Host "2. Name it: $repoName" -ForegroundColor White
    Write-Host "3. Make it Public" -ForegroundColor White
    Write-Host "4. DO NOT initialize with README" -ForegroundColor White
    Write-Host "5. Click 'Create repository'" -ForegroundColor White
    Write-Host ""
    $confirm2 = Read-Host "Press Enter when repository is created, or 'q' to quit"
    if ($confirm2 -eq "q") { exit }
}

# Add remote
Write-Host "`nAdding remote repository..." -ForegroundColor Yellow
git remote remove origin 2>$null
git remote add origin "https://github.com/$username/$repoName.git"

if ($LASTEXITCODE -ne 0) {
    Write-Host "Error adding remote. Check your repository URL." -ForegroundColor Red
    exit 1
}

# Rename branch to main
Write-Host "Renaming branch to main..." -ForegroundColor Yellow
git branch -M main

# Push to GitHub
Write-Host "Pushing to GitHub..." -ForegroundColor Yellow
Write-Host "(You may be prompted for GitHub credentials)" -ForegroundColor Gray
Write-Host ""

git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✓ Successfully pushed to GitHub!" -ForegroundColor Green
    Write-Host "`nYour repository: https://github.com/$username/$repoName" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "To enable GitHub Pages:" -ForegroundColor Yellow
    Write-Host "1. Go to: https://github.com/$username/$repoName/settings/pages" -ForegroundColor White
    Write-Host "2. Source: Deploy from a branch" -ForegroundColor White
    Write-Host "3. Branch: main, Folder: / (root)" -ForegroundColor White
    Write-Host "4. Click Save" -ForegroundColor White
    Write-Host ""
    Write-Host "Your site will be live at:" -ForegroundColor Yellow
    Write-Host "https://$username.github.io/$repoName/" -ForegroundColor Cyan
} else {
    Write-Host "`n✗ Push failed. Common issues:" -ForegroundColor Red
    Write-Host "- Repository doesn't exist on GitHub" -ForegroundColor White
    Write-Host "- Authentication failed (use Personal Access Token)" -ForegroundColor White
    Write-Host "- Check your internet connection" -ForegroundColor White
    Write-Host ""
    Write-Host "For authentication help, see: https://docs.github.com/en/authentication" -ForegroundColor Yellow
}

