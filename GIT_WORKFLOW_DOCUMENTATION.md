# Git Workflow Documentation
**Date Created:** August 12, 2025  
**Status:** Working and Tested  

## 🎯 What We Figured Out

The key issues with the original git instructions were:
1. **SSH Key Authentication:** The `git` user on the central server doesn't have password authentication
2. **Repository Ownership:** New repositories need proper ownership to allow pushes
3. **User Authentication:** Using `jhb` user works better than `git` user for central repository access

## 🚀 Working Git Workflow

### Prerequisites (One-time setup)
```bash
# 1. Configure git with correct credentials
git config --global user.name "jhb740"
git config --global user.email "jbarksdale@advanced-power.com"

# 2. Ensure SSH agent is running and key is loaded
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_rsa

# 3. Verify SSH access to central server
ssh jhb@10.113.30.253 'echo "SSH connection works"'
```

### Repository Setup (for new projects)
```bash
# 1. Initialize local git repository
git init
git branch -m main

# 2. Create repository on central server
ssh jhb@10.113.30.253 'sudo -u git git init --bare /srv/git/PROJECT_NAME.git'
ssh jhb@10.113.30.253 'sudo chown -R jhb:jhb /srv/git/PROJECT_NAME.git'

# 3. Create GitHub repository
gh repo create jhb740/PROJECT_NAME --public --description "Description here"

# 4. Add remotes
git remote add central jhb@10.113.30.253:/srv/git/PROJECT_NAME.git
git remote add github https://github.com/jhb740/PROJECT_NAME.git

# 5. Make initial commit and push
git add .
git commit -m "Initial commit"
git push central main
git push github main
```

### Daily Workflow (using automation script)
```bash
# Use the git-save.sh script for streamlined commits
./git-save.sh "Your commit message here"
```

## 🔧 Manual Commands (if script not available)
```bash
# Add and commit changes
git add .
git commit -m "Your commit message"

# Push to both repositories
git push central main
git push github main
```

## 🛠️ Troubleshooting Solutions

### SSH Authentication Issues
- **Problem:** "Too many authentication failures"
- **Solution:** Use `jhb` user instead of `git` user for central repository

### Repository Ownership Issues  
- **Problem:** "detected dubious ownership"
- **Solution:** `ssh jhb@10.113.30.253 'sudo chown -R jhb:jhb /srv/git/REPO_NAME.git'`

### GitHub API Issues
- **Problem:** "HTTP 502: 502 Bad Gateway"
- **Solution:** Use full repository name: `gh repo create jhb740/REPO_NAME`

## 📋 Repository Information

### Current Project: github_repo
- **Local Path:** `/home/jhb/agents/github_repo`
- **Central Repository:** `jhb@10.113.30.253:/srv/git/github_repo.git`
- **GitHub Repository:** `https://github.com/jhb740/github_repo.git`
- **Remotes Configured:**
  ```
  central	jhb@10.113.30.253:/srv/git/github_repo.git
  github	https://github.com/jhb740/github_repo.git
  ```

### Available Central Repositories
```
/srv/git/advanced-power-crawler.git
/srv/git/ai_trainer.git
/srv/git/ap-scraper-r2.git
/srv/git/company-project.git
/srv/git/emailgpt.git
/srv/git/email-utility-portal.git
/srv/git/gateway-analyzer.git
/srv/git/github_repo.git
/srv/git/monitor.git
/srv/git/network-monitor.git
/srv/git/scripts.git
/srv/git/web-project.git
/srv/git/wsl-troubleshooting.git
```

## 🎯 Key Improvements Made

1. **Simplified Authentication:** Use `jhb` user instead of struggling with `git` user SSH keys
2. **Automated Repository Creation:** Created working commands for both central and GitHub
3. **Ownership Management:** Figured out the correct ownership settings
4. **Streamlined Script:** Created `git-save.sh` for one-command commits to all repositories
5. **Clear Documentation:** This file explains exactly what works and why

## 🔄 Future Repository Setup Template

For any new project, use this template:
```bash
# Replace PROJECT_NAME with your actual project name
export PROJECT_NAME="your_project_name"

# Setup
cd /home/jhb/agents/$PROJECT_NAME
git init && git branch -m main

# Central repo
ssh jhb@10.113.30.253 "sudo -u git git init --bare /srv/git/${PROJECT_NAME}.git && sudo chown -R jhb:jhb /srv/git/${PROJECT_NAME}.git"

# GitHub repo  
gh repo create jhb740/$PROJECT_NAME --public --description "Description"

# Remotes
git remote add central jhb@10.113.30.253:/srv/git/${PROJECT_NAME}.git
git remote add github https://github.com/jhb740/${PROJECT_NAME}.git

# Copy the git-save.sh script to the project directory
cp /home/jhb/agents/github_repo/git-save.sh ./

# Initial commit
git add .
./git-save.sh "🎉 Initial commit for $PROJECT_NAME"
```

## ✅ Verification Commands
```bash
# Check remotes
git remote -v

# Check SSH access
ssh jhb@10.113.30.253 'ls -la /srv/git/' | grep $(basename $(pwd))

# Check GitHub CLI auth
gh auth status

# Test pushes
git push central main
git push github main
```

---

**🎉 This workflow is now tested and working!**  
**Use `./git-save.sh "message"` for effortless commits to all repositories.**
