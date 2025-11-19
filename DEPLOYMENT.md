# Deployment Guide for Streamlit Community Cloud

## Prerequisites
- GitHub account
- Streamlit Community Cloud account (sign up at https://streamlit.io/cloud)

## Step-by-Step Deployment Instructions

### 1. Create a GitHub Repository

1. Go to https://github.com/new
2. Create a new repository (e.g., `paint-defect-classification`)
3. **DO NOT** initialize with README, .gitignore, or license (we already have these)
4. Click "Create repository"

### 2. Push Your Code to GitHub

Run these commands in your terminal (replace `YOUR_USERNAME` and `REPO_NAME` with your actual values):

```bash
# Add the remote repository
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

### 3. Deploy to Streamlit Community Cloud

1. Go to https://share.streamlit.io/
2. Click "New app"
3. Sign in with your GitHub account if prompted
4. Select your repository: `YOUR_USERNAME/REPO_NAME`
5. Select branch: `main`
6. Main file path: `streamlit_app.py`
7. Click "Deploy"

### 4. Wait for Deployment

- Streamlit will automatically install dependencies from `requirements.txt`
- The app will be available at: `https://YOUR_APP_NAME.streamlit.app`

## Important Notes

- Make sure `requirements.txt` is in the root directory (✓ Already done)
- Make sure `streamlit_app.py` is in the root directory (✓ Already done)
- The app will automatically update when you push changes to GitHub

## Troubleshooting

If deployment fails:
1. Check that all dependencies in `requirements.txt` are correct
2. Ensure Python version compatibility (3.8+)
3. Check the deployment logs in Streamlit Community Cloud dashboard

