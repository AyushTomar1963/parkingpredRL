# Git Repository Initialization

## Step 1: Initialize Git Repository

```bash
# Navigate to project directory
cd c:\Users\Ayush\codingprojects\RL

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: RL experiments with Gymnasium and TensorFlow"
```

## Step 2: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `RL-experiments` (or your preferred name)
3. Description: "Reinforcement Learning algorithms implementation"
4. Choose Public or Private
5. **DO NOT** initialize with README (we already have one)
6. Click "Create repository"

## Step 3: Connect to GitHub

```bash
# Add remote origin (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/RL-experiments.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

## Step 4: Verify Upload

Visit your GitHub repository URL to see all files uploaded.

## Future Updates

```bash
# After making changes
git add .
git commit -m "Description of changes"
git push
```

## Recommended .gitignore

Already created! The `.gitignore` file excludes:
- Virtual environment (.venv/)
- Python cache (__pycache__/)
- Model weights (optional)
- IDE files
- Logs and temporary files

## Branch Strategy (Optional)

```bash
# Create development branch
git checkout -b develop

# Create feature branch
git checkout -b feature/new-algorithm

# Merge back to main
git checkout main
git merge feature/new-algorithm
```

## Repository Badges (Optional)

Add to README.md:

```markdown
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.20-orange.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
```

## Tips

- Commit frequently with meaningful messages
- Don't commit large model files (use Git LFS if needed)
- Keep sensitive data out of repository
- Use branches for experimental features
- Write clear commit messages

## Example Commit Messages

```
✅ Good:
- "Add SARSA implementation for CliffWalking"
- "Fix BGR conversion in random agent"
- "Update requirements.txt with TensorFlow 2.20"

❌ Bad:
- "Update"
- "Fix bug"
- "Changes"
```
