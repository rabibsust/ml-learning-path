# Lesson 1: Terminal Navigation

## Introduction to the Command Line

The command line (terminal, shell) is a text-based interface for interacting with your computer. While it may seem intimidating at first, mastering it will make you a more efficient developer.

### Why Learn the Command Line?

- **Speed**: Many tasks are faster via command line than GUI
- **Power**: Access to tools not available in graphical interfaces
- **Automation**: Script repetitive tasks
- **Remote Access**: Essential for working with servers
- **Version Control**: Git is primarily a command-line tool

---

## Understanding the Prompt

When you open a terminal, you'll see a **prompt**:

```bash
username@hostname:~$
```

- `username` - Your user account
- `hostname` - Your computer's name
- `~` - Current directory (~ means home directory)
- `$` - Ready for input (# for root user)

---

## Essential Navigation Commands

### pwd - Print Working Directory

Shows your current location in the filesystem.

```bash
$ pwd
/Users/username
```

**Try it now!** Open your terminal and type `pwd`.

---

### ls - List Directory Contents

Lists files and folders in the current directory.

```bash
# Basic listing
$ ls
Documents  Downloads  Pictures  Desktop

# Long format (detailed)
$ ls -l
drwxr-xr-x  5 user staff 160 Jan 15 10:00 Documents
drwxr-xr-x  3 user staff  96 Jan 14 09:30 Downloads

# Show hidden files (start with .)
$ ls -a
.  ..  .bashrc  .config  Documents  Downloads

# Combine flags
$ ls -la
$ ls -lah  # Human-readable sizes
```

**Understanding `ls -l` output:**
```
drwxr-xr-x  5 user staff 160 Jan 15 10:00 Documents
│└──┬───┘  │  │    │     │   └────┬─────┘ └───┬───┘
│   │      │  │    │     │        │           └─ Name
│   │      │  │    │     │        └─ Modified date
│   │      │  │    │     └─ Size in bytes
│   │      │  │    └─ Group
│   │      │  └─ Owner
│   │      └─ Number of links
│   └─ Permissions (rwx for owner, group, others)
└─ Type (d=directory, -=file, l=link)
```

---

### cd - Change Directory

Navigate between directories.

```bash
# Go to a directory
$ cd Documents

# Go to home directory
$ cd
$ cd ~

# Go to parent directory
$ cd ..

# Go to previous directory
$ cd -

# Go to root directory
$ cd /

# Go to absolute path
$ cd /Users/username/Documents

# Go to relative path
$ cd ./projects/myapp
```

**Path Types:**
- **Absolute path**: Starts from root `/` → `/Users/username/Documents`
- **Relative path**: Starts from current location → `Documents/work`

**Special directories:**
- `.` - Current directory
- `..` - Parent directory
- `~` - Home directory
- `/` - Root directory

---

## Interactive Exercise 1: Navigation

Try these commands in order:

```bash
# 1. Check where you are
pwd

# 2. Go to your home directory
cd ~

# 3. List contents
ls -la

# 4. Create a practice directory
mkdir practice

# 5. Enter the practice directory
cd practice

# 6. Verify your location
pwd

# 7. Go back to parent
cd ..

# 8. Remove practice directory
rmdir practice
```

---

## Understanding the Filesystem

### Linux/macOS Directory Structure

```
/
├── bin/        # Essential command binaries
├── etc/        # System configuration files
├── home/       # User home directories (Linux)
├── Users/      # User home directories (macOS)
├── tmp/        # Temporary files
├── usr/        # User programs and data
│   ├── bin/    # User command binaries
│   ├── lib/    # Libraries
│   └── local/  # Locally installed software
├── var/        # Variable data (logs, databases)
└── dev/        # Device files
```

### Your Home Directory

```
~/ (or /Users/username)
├── Documents/
├── Downloads/
├── Desktop/
├── Pictures/
├── .bashrc        # Bash configuration
├── .zshrc         # Zsh configuration
├── .gitconfig     # Git configuration
└── .ssh/          # SSH keys
```

---

## Tab Completion

**One of the most useful features!**

Press `Tab` to auto-complete:

```bash
# Type partial name and press Tab
$ cd Doc[Tab]
$ cd Documents/

# Double-Tab shows all options
$ cd D[Tab][Tab]
Desktop/   Documents/   Downloads/
```

---

## Command History

Navigate through previous commands:

```bash
# Up/Down arrows scroll through history

# Search history
$ history
$ history | grep "search term"

# Re-run last command
$ !!

# Re-run command starting with 'cd'
$ !cd

# Reverse search (Ctrl+R, then type)
(reverse-i-search)`cd': cd Documents
```

---

## Keyboard Shortcuts

Essential shortcuts to memorize:

| Shortcut | Action |
|----------|--------|
| `Ctrl + C` | Cancel current command |
| `Ctrl + L` | Clear screen |
| `Ctrl + A` | Move to beginning of line |
| `Ctrl + E` | Move to end of line |
| `Ctrl + U` | Delete line before cursor |
| `Ctrl + K` | Delete line after cursor |
| `Ctrl + W` | Delete word before cursor |
| `Ctrl + R` | Search command history |
| `Ctrl + D` | Exit terminal |
| `Tab` | Auto-complete |

---

## Quick Quiz

1. What command shows your current directory?
2. How do you go to your home directory?
3. What does `ls -la` show that `ls` doesn't?
4. What does `..` represent?
5. How do you go to the previous directory you were in?

<details>
<summary>Answers</summary>

1. `pwd`
2. `cd` or `cd ~`
3. Hidden files (starting with .) and detailed information
4. Parent directory
5. `cd -`

</details>

---

## Practice Exercises

### Exercise 1: Directory Explorer
```bash
# Navigate to different directories and explore
cd /
ls -la
cd /usr
ls
cd /usr/bin
ls | head -20
cd ~
```

### Exercise 2: Create a Project Structure
```bash
cd ~
mkdir -p projects/my-first-project/{src,tests,docs}
cd projects/my-first-project
ls -la
tree  # If installed, shows directory tree
```

### Exercise 3: Navigation Challenge
```bash
# Start from home
cd ~

# Go to /etc, then to /var/log, then back home
# Try to do it in as few commands as possible!
```

---

## Common Mistakes to Avoid

1. **Spaces in paths**: Use quotes or escape
   ```bash
   # Wrong
   cd My Documents

   # Correct
   cd "My Documents"
   cd My\ Documents
   ```

2. **Case sensitivity**: Linux/macOS are case-sensitive
   ```bash
   # These are different!
   cd Documents
   cd documents
   ```

3. **Forgetting where you are**: Always check with `pwd`

---

## Summary

- `pwd` - Print working directory
- `ls` - List directory contents
- `cd` - Change directory
- `Tab` - Auto-complete (use it constantly!)
- `Ctrl+C` - Cancel command
- `Ctrl+R` - Search history

**Next Lesson**: File Operations (creating, copying, moving, deleting files)

---

## Homework

1. Practice navigating your filesystem for 15 minutes
2. Explore the `/usr` directory
3. Find where your shell configuration file is (~/.bashrc or ~/.zshrc)
4. Count how many items are in your home directory
5. Use tab completion for every path you type
