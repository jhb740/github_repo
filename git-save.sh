#!/bin/bash
# Git Commit and Push Automation Script
# Streamlined workflow for committing to local, central repo, and GitHub
# 
# Usage: ./git-save.sh "commit message"
# Example: ./git-save.sh "Add new feature X"

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}🔧${NC} $1"
}

print_success() {
    echo -e "${GREEN}✅${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠️${NC} $1"
}

print_error() {
    echo -e "${RED}❌${NC} $1"
}

# Check if commit message provided
if [ $# -eq 0 ]; then
    print_error "Please provide a commit message"
    echo "Usage: $0 \"commit message\""
    exit 1
fi

COMMIT_MSG="$1"

print_status "Starting git save process..."

# Check if we're in a git repository
if ! git rev-parse --git-dir > /dev/null 2>&1; then
    print_error "Not in a git repository"
    exit 1
fi

# Check for changes (including untracked files)
if git diff --quiet && git diff --cached --quiet && [ -z "$(git ls-files --others --exclude-standard)" ]; then
    print_warning "No changes to commit"
    exit 0
fi

# Add all changes
print_status "Adding all changes..."
git add .

# Show what we're about to commit
print_status "Changes to be committed:"
git status --short

# Commit the changes
print_status "Committing changes..."
git commit -m "$COMMIT_MSG"
print_success "Local commit completed"

# Push to central repository
print_status "Pushing to central repository..."
if git push central main 2>/dev/null; then
    print_success "Central repository updated"
else
    print_warning "Central repository push failed (will continue with GitHub)"
fi

# Push to GitHub
print_status "Pushing to GitHub..."
if git push github main; then
    print_success "GitHub repository updated"
else
    print_error "GitHub push failed"
    exit 1
fi

print_success "🎉 All repositories updated successfully!"
print_status "View on GitHub: https://github.com/jhb740/$(basename $(pwd)).git"
