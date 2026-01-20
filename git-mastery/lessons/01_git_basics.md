# Lesson 1: Git Basics

## What is Git?

Git is a **distributed version control system** that tracks changes to files over time. It allows you to:

- Track every change made to your code
- Revert to previous versions
- Collaborate with others
- Work on multiple features simultaneously

### Why Use Version Control?

Without version control:
```
project/
├── main_v1.py
├── main_v2.py
├── main_v2_final.py
├── main_v2_final_REALLY_FINAL.py
└── main_backup_dont_delete.py
```

With Git:
```
project/
└── main.py  (with full history available!)
```

---

## Installation and Setup

### Install Git

**macOS:**
```bash
# Using Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install git
```

**Windows:**
Download from [git-scm.com](https://git-scm.com/)

### Verify Installation

```bash
$ git --version
git version 2.39.0
```

---

## Initial Configuration

Configure your identity (required before first commit):

```bash
# Set your name
git config --global user.name "Your Name"

# Set your email
git config --global user.email "your.email@example.com"

# Set default branch name
git config --global init.defaultBranch main

# Set default editor
git config --global core.editor "code --wait"  # For VS Code
git config --global core.editor "vim"          # For Vim

# Enable colored output
git config --global color.ui auto

# View all settings
git config --list
```

---

## Core Concepts

### The Three States

Files in a Git repository can be in one of three states:

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│   Working Directory    Staging Area    Repository          │
│   (Your files)         (Index)         (.git directory)    │
│                                                             │
│   ┌──────────┐        ┌──────────┐    ┌──────────┐        │
│   │          │  add   │          │commit│          │        │
│   │ Modified │ ────── │ Staged   │─────▶│Committed │        │
│   │          │        │          │      │          │        │
│   └──────────┘        └──────────┘      └──────────┘        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

1. **Working Directory**: Your actual files on disk
2. **Staging Area (Index)**: Files marked to be included in the next commit
3. **Repository**: The committed history stored in `.git`

---

## Creating a Repository

### Initialize a New Repository

```bash
# Create a new project directory
mkdir my-project
cd my-project

# Initialize Git repository
git init

# Output: Initialized empty Git repository in /path/to/my-project/.git/
```

This creates a hidden `.git` directory containing all Git data.

### Clone an Existing Repository

```bash
# Clone from URL
git clone https://github.com/username/repository.git

# Clone into specific directory
git clone https://github.com/username/repository.git my-folder

# Clone with specific branch
git clone -b develop https://github.com/username/repository.git
```

---

## Basic Workflow

### 1. Check Status

```bash
$ git status

On branch main
No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        hello.py

nothing added to commit but untracked files present
```

**Status shorthand:**
```bash
$ git status -s
?? hello.py      # ?? = untracked
 M modified.py   # M = modified
A  staged.py     # A = added/staged
```

---

### 2. Stage Changes

```bash
# Stage a specific file
git add hello.py

# Stage multiple files
git add file1.py file2.py

# Stage all changes in current directory
git add .

# Stage all changes in entire repository
git add -A

# Stage parts of a file interactively
git add -p filename.py
```

---

### 3. Commit Changes

```bash
# Commit with message
git commit -m "Add initial hello.py file"

# Commit with multi-line message
git commit -m "Add user authentication

- Implement login/logout functionality
- Add session management
- Create user model"

# Stage and commit all tracked files
git commit -am "Update all files"

# Open editor for commit message
git commit
```

### Writing Good Commit Messages

**Format:**
```
<type>: <short summary> (50 chars max)

<optional body with more details>
(wrap at 72 characters)

<optional footer>
```

**Good examples:**
```
feat: Add user registration form

fix: Resolve null pointer exception in user service

docs: Update API documentation for v2 endpoints

refactor: Extract validation logic into separate module
```

**Bad examples:**
```
fix stuff
updates
WIP
asdfasdf
```

---

### 4. View History

```bash
# View commit history
git log

# Compact one-line format
git log --oneline

# With graph
git log --oneline --graph

# Last 5 commits
git log -5

# Show changes in each commit
git log -p

# Show stats
git log --stat

# Filter by author
git log --author="name"

# Filter by date
git log --since="2024-01-01" --until="2024-01-31"

# Search commit messages
git log --grep="fix"
```

**Sample output:**
```bash
$ git log --oneline
a1b2c3d (HEAD -> main) Add user authentication
e4f5g6h Fix login bug
i7j8k9l Initial commit
```

---

## Viewing Changes

### git diff - Show Differences

```bash
# Changes in working directory (not staged)
git diff

# Changes that are staged
git diff --staged
git diff --cached  # Same as --staged

# Changes between commits
git diff a1b2c3d e4f5g6h

# Changes in a specific file
git diff filename.py

# Summary of changes
git diff --stat
```

**Reading diff output:**
```diff
diff --git a/hello.py b/hello.py
index 1234567..abcdefg 100644
--- a/hello.py
+++ b/hello.py
@@ -1,3 +1,4 @@
 def greet():
-    print("Hello")
+    print("Hello, World!")
+    return True
```

- Lines starting with `-` were removed
- Lines starting with `+` were added
- `@@` shows line numbers

---

## Undoing Changes

### Unstage Files

```bash
# Unstage a file (keep changes in working directory)
git restore --staged filename.py

# Unstage all files
git restore --staged .

# Old syntax (still works)
git reset HEAD filename.py
```

### Discard Working Directory Changes

```bash
# Discard changes in a file
git restore filename.py

# Discard all changes
git restore .

# Old syntax
git checkout -- filename.py
```

### Amend Last Commit

```bash
# Change last commit message
git commit --amend -m "New message"

# Add forgotten files to last commit
git add forgotten_file.py
git commit --amend --no-edit
```

⚠️ **Warning**: Only amend commits that haven't been pushed!

---

## .gitignore

Tell Git which files to ignore:

```bash
# Create .gitignore file
touch .gitignore
```

**Common .gitignore patterns:**
```gitignore
# Byte-compiled / optimized files
__pycache__/
*.py[cod]
*$py.class

# Virtual environments
venv/
env/
.venv/

# IDE settings
.idea/
.vscode/
*.swp

# OS files
.DS_Store
Thumbs.db

# Environment variables
.env
.env.local

# Logs
*.log
logs/

# Build directories
build/
dist/
*.egg-info/

# Dependencies
node_modules/

# Jupyter Notebooks
.ipynb_checkpoints/

# Secrets
*.pem
*.key
secrets.yaml
```

**Global gitignore:**
```bash
# Create global gitignore
git config --global core.excludesFile ~/.gitignore_global
```

---

## Interactive Exercise

```bash
# 1. Create a new project
mkdir git-practice
cd git-practice
git init

# 2. Create some files
echo "# My Project" > README.md
echo "print('Hello, World!')" > main.py

# 3. Check status
git status

# 4. Stage files
git add README.md main.py

# 5. Commit
git commit -m "Initial commit: Add README and main.py"

# 6. Make changes
echo "print('Updated!')" >> main.py

# 7. View changes
git diff

# 8. Stage and commit
git add main.py
git commit -m "Update main.py with new print statement"

# 9. View history
git log --oneline

# 10. Check status
git status
```

---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `git init` | Initialize new repository |
| `git clone <url>` | Clone existing repository |
| `git status` | Show working tree status |
| `git add <file>` | Stage file for commit |
| `git commit -m "msg"` | Commit staged changes |
| `git log` | View commit history |
| `git diff` | Show unstaged changes |
| `git diff --staged` | Show staged changes |
| `git restore <file>` | Discard working changes |
| `git restore --staged` | Unstage file |

---

## Quiz

1. What are the three states of files in Git?
2. What command stages all changes?
3. How do you view the commit history?
4. What's the difference between `git diff` and `git diff --staged`?
5. How do you write a multi-line commit message?

<details>
<summary>Answers</summary>

1. Working Directory, Staging Area (Index), Repository
2. `git add .` or `git add -A`
3. `git log` (or `git log --oneline` for compact view)
4. `git diff` shows unstaged changes; `git diff --staged` shows staged changes
5. Use `git commit` without `-m` to open editor, or use multiple `-m` flags

</details>

---

## Summary

You learned:
- What Git is and why it's essential
- How to configure Git
- The three states of files
- Basic workflow: status → add → commit
- How to view history and changes
- How to undo changes
- Using .gitignore

**Next Lesson**: Branching and Merging
