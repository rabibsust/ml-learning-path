# Lesson 2: Branching and Merging

## What are Branches?

Branches allow you to diverge from the main line of development and work on features independently.

```
              feature-branch
              ↓
        C4 -- C5
       /
C1 -- C2 -- C3 -- C6  (main)
```

### Why Use Branches?

- **Isolation**: Work on features without affecting main code
- **Experimentation**: Try ideas safely
- **Collaboration**: Multiple people work on different features
- **Release Management**: Maintain different versions

---

## Branch Basics

### View Branches

```bash
# List local branches
$ git branch
* main
  feature-login
  bugfix-header

# List all branches (including remote)
$ git branch -a

# List with more info
$ git branch -v

# List branches merged into current
$ git branch --merged

# List branches not yet merged
$ git branch --no-merged
```

The `*` indicates the current branch.

---

### Create Branches

```bash
# Create a new branch
git branch feature-login

# Create and switch to new branch
git checkout -b feature-login

# Modern syntax (Git 2.23+)
git switch -c feature-login

# Create branch from specific commit
git branch feature-login a1b2c3d

# Create branch from another branch
git branch feature-login develop
```

---

### Switch Branches

```bash
# Switch to existing branch
git checkout main
git switch main  # Modern syntax

# Switch to previous branch
git checkout -
git switch -
```

⚠️ **Note**: Uncommitted changes must be committed, stashed, or discarded before switching branches.

---

### Delete Branches

```bash
# Delete merged branch
git branch -d feature-login

# Force delete (unmerged branch)
git branch -D feature-login

# Delete remote branch
git push origin --delete feature-login
```

---

### Rename Branches

```bash
# Rename current branch
git branch -m new-name

# Rename a different branch
git branch -m old-name new-name
```

---

## Merging

### Basic Merge

```bash
# Switch to target branch
git checkout main

# Merge feature branch into current branch
git merge feature-login
```

### Types of Merges

#### 1. Fast-Forward Merge

When the target branch has no new commits:

```
Before:
main:    C1 -- C2
                 \
feature:          C3 -- C4

After merge:
main:    C1 -- C2 -- C3 -- C4
```

```bash
$ git merge feature
Updating a1b2c3d..e4f5g6h
Fast-forward
 file.py | 10 ++++++++++
 1 file changed, 10 insertions(+)
```

#### 2. Three-Way Merge

When both branches have new commits:

```
Before:
main:    C1 -- C2 -- C5
                 \
feature:          C3 -- C4

After merge:
main:    C1 -- C2 -- C5 -- M (merge commit)
                 \       /
feature:          C3 -- C4
```

```bash
$ git merge feature
Merge made by the 'ort' strategy.
 file.py | 10 ++++++++++
 1 file changed, 10 insertions(+)
```

---

### Merge Options

```bash
# No fast-forward (always create merge commit)
git merge --no-ff feature

# Fast-forward only (fail if not possible)
git merge --ff-only feature

# Squash all commits into one
git merge --squash feature
git commit -m "Add feature"

# Abort a merge in progress
git merge --abort
```

---

## Handling Merge Conflicts

### When Conflicts Occur

Conflicts happen when:
- Same lines modified in both branches
- A file deleted in one branch, modified in another

### Identifying Conflicts

```bash
$ git merge feature
Auto-merging file.py
CONFLICT (content): Merge conflict in file.py
Automatic merge failed; fix conflicts and then commit the result.
```

### Conflict Markers

```python
<<<<<<< HEAD
def greet():
    print("Hello from main")
=======
def greet():
    print("Hello from feature")
>>>>>>> feature
```

- `<<<<<<< HEAD`: Current branch content
- `=======`: Separator
- `>>>>>>> feature`: Incoming branch content

### Resolving Conflicts

1. **Open the conflicted file**
2. **Edit to resolve** (choose one version, combine, or write new)
3. **Remove conflict markers**
4. **Stage the resolved file**
5. **Complete the merge**

```bash
# After editing the file
git add file.py

# Complete the merge
git commit -m "Merge feature, resolve conflict in file.py"
```

### Conflict Resolution Tools

```bash
# Use visual merge tool
git mergetool

# Configure merge tool (e.g., VS Code)
git config --global merge.tool vscode
git config --global mergetool.vscode.cmd 'code --wait $MERGED'
```

---

## Rebasing

### What is Rebasing?

Rebasing replays your commits on top of another branch:

```
Before:
main:    C1 -- C2 -- C5
                 \
feature:          C3 -- C4

After rebase:
main:    C1 -- C2 -- C5
                       \
feature:                C3' -- C4'
```

### Basic Rebase

```bash
# On feature branch
git checkout feature
git rebase main

# Or in one command
git rebase main feature
```

### Interactive Rebase

Clean up commits before merging:

```bash
# Rebase last 3 commits interactively
git rebase -i HEAD~3
```

Interactive options:
- `pick` - Use commit as is
- `reword` - Change commit message
- `edit` - Stop to amend commit
- `squash` - Combine with previous commit
- `fixup` - Like squash, discard message
- `drop` - Remove commit

```bash
# Example: Squash last 3 commits
pick a1b2c3d First commit
squash e4f5g6h Second commit
squash i7j8k9l Third commit
```

### Rebase vs Merge

| Merge | Rebase |
|-------|--------|
| Preserves history | Rewrites history |
| Creates merge commits | Linear history |
| Safe for shared branches | Use only on local branches |
| Shows when branches joined | Cleaner log |

⚠️ **Golden Rule**: Never rebase commits that have been pushed to a shared repository!

---

## Cherry-Pick

Apply specific commits from another branch:

```bash
# Apply a single commit
git cherry-pick a1b2c3d

# Apply multiple commits
git cherry-pick a1b2c3d e4f5g6h

# Cherry-pick without committing
git cherry-pick --no-commit a1b2c3d

# Continue after resolving conflicts
git cherry-pick --continue

# Abort cherry-pick
git cherry-pick --abort
```

---

## Stashing

Temporarily save uncommitted changes:

```bash
# Stash current changes
git stash

# Stash with description
git stash save "Work in progress on feature X"

# Include untracked files
git stash -u

# List stashes
git stash list

# Apply most recent stash (keep in stash list)
git stash apply

# Apply and remove from stash list
git stash pop

# Apply specific stash
git stash apply stash@{2}

# View stash contents
git stash show -p stash@{0}

# Drop a stash
git stash drop stash@{0}

# Clear all stashes
git stash clear
```

### Use Case: Switching Branches with Uncommitted Changes

```bash
# You're working on feature but need to fix a bug
git stash

# Switch to main and fix bug
git checkout main
git checkout -b hotfix
# ... fix bug ...
git commit -m "Fix critical bug"
git checkout main
git merge hotfix

# Go back to feature work
git checkout feature
git stash pop
```

---

## Branching Strategies

### 1. Feature Branch Workflow

```
main:     C1 -- C2 -- M1 -- C5 -- M2
                     /           /
feature-a:      C3-C4           /
                               /
feature-b:                C6-C7
```

- Create branch for each feature
- Merge to main when complete
- Delete branch after merge

### 2. Git Flow

```
main:     C1 ------------ M1 (release)
           \              /
develop:    C2 -- C3 -- C4
             \    /
feature:      F1-F2
```

Branches:
- `main`: Production code
- `develop`: Integration branch
- `feature/*`: New features
- `release/*`: Release preparation
- `hotfix/*`: Production fixes

### 3. GitHub Flow (Simple)

```
main:     C1 -- C2 -- M1 -- M2
                     /       \
feature-a:      C3-C4         \
                               \
feature-b:                  C5-C6
```

- Only `main` and feature branches
- Deploy from main
- Simple and effective for most teams

---

## Branch Visualization

```bash
# Simple graph
git log --oneline --graph

# All branches
git log --oneline --graph --all

# Decorated (show branch names)
git log --oneline --graph --all --decorate

# Create alias
git config --global alias.lg "log --oneline --graph --all --decorate"
git lg
```

---

## Interactive Exercise

```bash
# 1. Create a repository
mkdir branch-practice && cd branch-practice
git init
echo "# Project" > README.md
git add README.md
git commit -m "Initial commit"

# 2. Create and switch to feature branch
git checkout -b feature-login

# 3. Make changes on feature branch
echo "def login(): pass" > auth.py
git add auth.py
git commit -m "Add login function"

# 4. Switch back to main
git checkout main

# 5. Make changes on main
echo "def main(): pass" > main.py
git add main.py
git commit -m "Add main function"

# 6. Merge feature branch
git merge feature-login

# 7. View history
git log --oneline --graph --all

# 8. Clean up
git branch -d feature-login
```

---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `git branch` | List branches |
| `git branch <name>` | Create branch |
| `git checkout <branch>` | Switch branch |
| `git checkout -b <name>` | Create and switch |
| `git switch <branch>` | Switch (modern) |
| `git switch -c <name>` | Create and switch (modern) |
| `git merge <branch>` | Merge branch |
| `git rebase <branch>` | Rebase onto branch |
| `git branch -d <name>` | Delete merged branch |
| `git branch -D <name>` | Force delete branch |
| `git stash` | Stash changes |
| `git stash pop` | Apply and remove stash |
| `git cherry-pick <hash>` | Apply specific commit |

---

## Quiz

1. How do you create and switch to a new branch in one command?
2. What's the difference between merge and rebase?
3. When should you NOT use rebase?
4. How do you resolve a merge conflict?
5. What does `git stash` do?

<details>
<summary>Answers</summary>

1. `git checkout -b branch-name` or `git switch -c branch-name`
2. Merge preserves history with merge commits; rebase rewrites history to be linear
3. Never rebase commits that have been pushed to a shared/public repository
4. Edit conflicted files, remove conflict markers, `git add`, then `git commit`
5. Temporarily saves uncommitted changes so you can switch branches

</details>

---

## Summary

You learned:
- Creating, switching, and deleting branches
- Merging branches (fast-forward and three-way)
- Resolving merge conflicts
- Rebasing and when to use it
- Cherry-picking specific commits
- Using stash for temporary saves
- Common branching strategies

**Next Lesson**: Remote Repositories and Collaboration
