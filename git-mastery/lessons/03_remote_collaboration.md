# Lesson 3: Remote Repositories and Collaboration

## Introduction to Remotes

A **remote** is a version of your repository hosted on a server (like GitHub, GitLab, Bitbucket). Remotes enable:

- Backup your code
- Share with others
- Collaborate on projects
- Deploy applications

---

## Working with Remotes

### View Remotes

```bash
# List remotes
$ git remote
origin

# List with URLs
$ git remote -v
origin  https://github.com/user/repo.git (fetch)
origin  https://github.com/user/repo.git (push)

# Show detailed info
$ git remote show origin
```

### Add a Remote

```bash
# Add a remote
git remote add origin https://github.com/user/repo.git

# Add additional remote (e.g., for upstream)
git remote add upstream https://github.com/original/repo.git
```

### Manage Remotes

```bash
# Rename a remote
git remote rename origin github

# Change remote URL
git remote set-url origin https://github.com/user/new-repo.git

# Remove a remote
git remote remove origin
```

---

## Pushing Changes

### Basic Push

```bash
# Push to remote
git push origin main

# Push and set upstream (track remote branch)
git push -u origin main

# After -u, you can just use:
git push
```

### Push Options

```bash
# Push all branches
git push --all origin

# Push tags
git push --tags

# Force push (DANGEROUS - use carefully!)
git push --force origin main
git push -f origin main

# Force push with lease (safer)
git push --force-with-lease origin main

# Delete remote branch
git push origin --delete feature-branch
```

⚠️ **Warning**: Never force push to shared branches unless absolutely necessary!

---

## Fetching and Pulling

### Fetch - Download Without Merge

```bash
# Fetch from default remote
git fetch

# Fetch from specific remote
git fetch origin

# Fetch specific branch
git fetch origin main

# Fetch all remotes
git fetch --all

# Clean up deleted remote branches
git fetch --prune
```

Fetch downloads changes but doesn't modify your working directory.

### Pull - Fetch + Merge

```bash
# Pull from tracked branch
git pull

# Pull from specific remote/branch
git pull origin main

# Pull with rebase instead of merge
git pull --rebase origin main

# Configure pull to always rebase
git config --global pull.rebase true
```

### Fetch vs Pull

```
git fetch:
Remote: C1 -- C2 -- C3 -- C4
Local:  C1 -- C2        (origin/main updated, main unchanged)

git pull:
Remote: C1 -- C2 -- C3 -- C4
Local:  C1 -- C2 -- C3 -- C4 (main merged with origin/main)
```

---

## Remote Branches

### Understanding Remote Tracking Branches

```bash
# List all branches (local and remote)
git branch -a

# Output:
* main
  feature-login
  remotes/origin/main
  remotes/origin/feature-api
```

- `main` - Local branch
- `origin/main` - Remote tracking branch (read-only reference)

### Track Remote Branches

```bash
# Create local branch from remote
git checkout -b feature origin/feature

# Modern syntax
git switch -c feature origin/feature

# Set upstream for existing branch
git branch --set-upstream-to=origin/main main
```

---

## Collaborative Workflow

### Fork and Pull Request Model

1. **Fork** the repository on GitHub
2. **Clone** your fork locally
3. **Add upstream** remote
4. **Create feature branch**
5. **Push** to your fork
6. **Create Pull Request**

```bash
# Clone your fork
git clone https://github.com/YOUR-USERNAME/repo.git
cd repo

# Add upstream (original repo)
git remote add upstream https://github.com/ORIGINAL-OWNER/repo.git

# Create feature branch
git checkout -b feature-xyz

# Make changes and commit
git add .
git commit -m "Add feature XYZ"

# Push to your fork
git push origin feature-xyz

# Then create Pull Request on GitHub
```

### Keeping Your Fork Updated

```bash
# Fetch upstream changes
git fetch upstream

# Switch to main
git checkout main

# Merge upstream changes
git merge upstream/main

# Push to your fork
git push origin main
```

Or with rebase:
```bash
git checkout main
git pull --rebase upstream main
git push origin main
```

---

## Pull Requests

### Creating a Pull Request (GitHub CLI)

```bash
# Install GitHub CLI
brew install gh

# Authenticate
gh auth login

# Create pull request
gh pr create --title "Add feature X" --body "Description of changes"

# Create with specific base branch
gh pr create --base develop --head feature-x

# Create draft PR
gh pr create --draft
```

### Reviewing Pull Requests

```bash
# List pull requests
gh pr list

# View PR details
gh pr view 123

# Check out PR locally
gh pr checkout 123

# Review PR
gh pr review 123 --approve
gh pr review 123 --request-changes --body "Please fix..."

# Merge PR
gh pr merge 123
gh pr merge 123 --squash
gh pr merge 123 --rebase
```

---

## Handling Conflicts in Pull Requests

When a PR has conflicts:

```bash
# Update your feature branch with main
git checkout feature-branch
git fetch origin
git merge origin/main

# Resolve conflicts
# ... edit conflicted files ...
git add .
git commit -m "Resolve merge conflicts"

# Push updated branch
git push origin feature-branch
```

Or using rebase:
```bash
git checkout feature-branch
git fetch origin
git rebase origin/main

# Resolve conflicts during rebase
# ... edit conflicted files ...
git add .
git rebase --continue

# Force push (branch history changed)
git push --force-with-lease origin feature-branch
```

---

## Tags

### Creating Tags

```bash
# Lightweight tag
git tag v1.0.0

# Annotated tag (recommended)
git tag -a v1.0.0 -m "Release version 1.0.0"

# Tag specific commit
git tag -a v1.0.0 a1b2c3d -m "Release version 1.0.0"
```

### Working with Tags

```bash
# List tags
git tag
git tag -l "v1.*"

# Show tag details
git show v1.0.0

# Push single tag
git push origin v1.0.0

# Push all tags
git push origin --tags

# Delete local tag
git tag -d v1.0.0

# Delete remote tag
git push origin --delete v1.0.0
```

---

## Best Practices for Collaboration

### 1. Commit Guidelines

- Write clear commit messages
- Make small, focused commits
- Don't commit sensitive data

### 2. Branch Guidelines

- Use descriptive branch names
- Keep branches short-lived
- Delete merged branches

### 3. Pull Request Guidelines

- Keep PRs small and focused
- Write clear descriptions
- Request specific reviewers
- Respond to feedback promptly

### 4. Communication

- Use PR comments for code discussions
- Use issues for bugs and features
- Document decisions

---

## Common Scenarios

### Scenario 1: Someone Else Pushed First

```bash
$ git push origin main
! [rejected]        main -> main (fetch first)

# Solution: Pull first
git pull origin main
# Resolve any conflicts
git push origin main
```

### Scenario 2: Undo a Push

```bash
# Revert the commit (creates new commit)
git revert HEAD
git push origin main

# Or reset (only if others haven't pulled!)
git reset --hard HEAD~1
git push --force-with-lease origin main
```

### Scenario 3: Wrong Branch Pushed

```bash
# Remove from remote
git push origin --delete wrong-branch

# Or reset remote branch
git push origin correct-commit:wrong-branch --force-with-lease
```

### Scenario 4: Update PR After Review

```bash
# Make requested changes
git add .
git commit -m "Address review feedback"
git push origin feature-branch

# Or amend last commit (if only small fixes)
git add .
git commit --amend --no-edit
git push --force-with-lease origin feature-branch
```

---

## SSH vs HTTPS

### HTTPS (Default)
```bash
# Clone with HTTPS
git clone https://github.com/user/repo.git

# Requires username/password or token
```

### SSH (Recommended)
```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your.email@example.com"

# Add to SSH agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
cat ~/.ssh/id_ed25519.pub
# Copy and add to GitHub Settings → SSH Keys

# Clone with SSH
git clone git@github.com:user/repo.git

# Test connection
ssh -T git@github.com
```

### Switch Remote URL

```bash
# HTTPS to SSH
git remote set-url origin git@github.com:user/repo.git

# SSH to HTTPS
git remote set-url origin https://github.com/user/repo.git
```

---

## Interactive Exercise

```bash
# This exercise simulates collaboration

# 1. Create a repo on GitHub (or use gh cli)
gh repo create my-collab-test --public --clone
cd my-collab-test

# 2. Create initial content
echo "# Collaboration Test" > README.md
git add README.md
git commit -m "Initial commit"
git push -u origin main

# 3. Create a feature branch
git checkout -b feature-greeting

# 4. Make changes
echo "def greet(): print('Hello!')" > greet.py
git add greet.py
git commit -m "Add greeting function"

# 5. Push feature branch
git push -u origin feature-greeting

# 6. Create pull request
gh pr create --title "Add greeting" --body "Adds a greeting function"

# 7. View PR
gh pr view

# 8. Merge PR
gh pr merge --squash

# 9. Clean up
git checkout main
git pull
git branch -d feature-greeting
```

---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `git remote -v` | List remotes |
| `git remote add <name> <url>` | Add remote |
| `git push origin <branch>` | Push to remote |
| `git push -u origin <branch>` | Push and track |
| `git fetch` | Download changes |
| `git pull` | Fetch and merge |
| `git pull --rebase` | Fetch and rebase |
| `git clone <url>` | Clone repository |
| `gh pr create` | Create pull request |
| `gh pr merge` | Merge pull request |

---

## Quiz

1. What's the difference between `git fetch` and `git pull`?
2. How do you set up tracking for a branch?
3. What is an upstream remote?
4. How do you safely force push?
5. What's the workflow for contributing to open source?

<details>
<summary>Answers</summary>

1. `fetch` downloads changes without merging; `pull` = fetch + merge
2. `git push -u origin branch` or `git branch --set-upstream-to=origin/branch`
3. The original repository you forked from
4. `git push --force-with-lease` (checks if remote has new commits)
5. Fork → Clone → Add upstream → Branch → Commit → Push → Pull Request

</details>

---

## Summary

You learned:
- Working with remote repositories
- Pushing and pulling changes
- Understanding remote tracking branches
- Fork and pull request workflow
- Creating and reviewing pull requests
- Working with tags
- Best practices for collaboration
- SSH vs HTTPS authentication

**You've completed the Git Mastery module!**

Continue to: Math Foundations for Machine Learning
