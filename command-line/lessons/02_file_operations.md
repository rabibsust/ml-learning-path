# Lesson 2: File Operations

## Introduction

Now that you can navigate the filesystem, let's learn how to manipulate files and directories. These are commands you'll use every day.

---

## Creating Files and Directories

### mkdir - Make Directory

```bash
# Create a single directory
$ mkdir projects

# Create nested directories (parents too)
$ mkdir -p projects/python/src

# Create multiple directories at once
$ mkdir dir1 dir2 dir3

# Create with specific permissions
$ mkdir -m 755 mydir
```

**Brace expansion** - Create multiple directories at once:
```bash
$ mkdir -p project/{src,tests,docs,config}
# Creates:
# project/
# ├── src/
# ├── tests/
# ├── docs/
# └── config/
```

---

### touch - Create Empty Files

```bash
# Create an empty file
$ touch myfile.txt

# Create multiple files
$ touch file1.txt file2.txt file3.txt

# Update timestamp of existing file
$ touch existing_file.txt
```

**Other ways to create files:**
```bash
# Create with content using echo
$ echo "Hello World" > hello.txt

# Create with here document
$ cat > myfile.txt << EOF
Line 1
Line 2
Line 3
EOF

# Create empty file with cat
$ cat > empty.txt
# (Press Ctrl+D to finish)
```

---

## Viewing File Contents

### cat - Concatenate and Display

```bash
# Display file contents
$ cat myfile.txt

# Display multiple files
$ cat file1.txt file2.txt

# Number all lines
$ cat -n myfile.txt

# Show line endings and tabs
$ cat -A myfile.txt
```

---

### less and more - Page Through Files

For large files, use `less` (more features) or `more`:

```bash
$ less largefile.txt
```

**less navigation:**
| Key | Action |
|-----|--------|
| `Space` | Next page |
| `b` | Previous page |
| `g` | Go to beginning |
| `G` | Go to end |
| `/pattern` | Search forward |
| `?pattern` | Search backward |
| `n` | Next search result |
| `N` | Previous search result |
| `q` | Quit |

---

### head and tail - View Beginning/End

```bash
# First 10 lines (default)
$ head myfile.txt

# First 20 lines
$ head -n 20 myfile.txt

# Last 10 lines
$ tail myfile.txt

# Last 20 lines
$ tail -n 20 myfile.txt

# Follow file updates in real-time (great for logs!)
$ tail -f /var/log/system.log
```

---

## Copying Files and Directories

### cp - Copy

```bash
# Copy file
$ cp source.txt destination.txt

# Copy to directory
$ cp myfile.txt /path/to/directory/

# Copy multiple files to directory
$ cp file1.txt file2.txt /path/to/directory/

# Copy directory recursively
$ cp -r source_dir/ destination_dir/

# Copy with verbose output
$ cp -v source.txt dest.txt

# Copy preserving attributes (timestamps, permissions)
$ cp -p source.txt dest.txt

# Interactive (prompt before overwrite)
$ cp -i source.txt dest.txt
```

**Common flags:**
- `-r` or `-R` - Recursive (for directories)
- `-v` - Verbose (show what's being copied)
- `-i` - Interactive (prompt before overwrite)
- `-p` - Preserve attributes
- `-n` - No clobber (don't overwrite)

---

## Moving and Renaming

### mv - Move/Rename

```bash
# Rename a file
$ mv oldname.txt newname.txt

# Move file to directory
$ mv myfile.txt /path/to/directory/

# Move multiple files
$ mv file1.txt file2.txt /path/to/directory/

# Move and rename
$ mv myfile.txt /path/to/directory/newname.txt

# Rename a directory
$ mv old_dirname new_dirname

# Move directory
$ mv mydir /path/to/destination/

# Interactive (prompt before overwrite)
$ mv -i source.txt dest.txt

# Verbose
$ mv -v source.txt dest.txt
```

**Note:** `mv` is also how you rename files in Unix/Linux!

---

## Deleting Files and Directories

### rm - Remove Files

```bash
# Remove a file
$ rm myfile.txt

# Remove multiple files
$ rm file1.txt file2.txt file3.txt

# Remove with confirmation
$ rm -i myfile.txt

# Force remove (no confirmation, no errors)
$ rm -f myfile.txt

# Remove directory and contents
$ rm -r mydir/

# DANGEROUS: Force remove directory
$ rm -rf mydir/

# Verbose (show what's being removed)
$ rm -v myfile.txt
```

**⚠️ WARNING**: `rm` is permanent! There's no recycle bin!

### rmdir - Remove Empty Directories

```bash
# Remove empty directory
$ rmdir empty_dir

# Remove multiple empty directories
$ rmdir dir1 dir2 dir3

# Remove parent directories if empty
$ rmdir -p parent/child/grandchild
```

---

## Interactive Exercise 2: File Operations

```bash
# 1. Create a project structure
mkdir -p ~/cli-practice/{src,tests,docs}
cd ~/cli-practice

# 2. Create some files
touch src/main.py src/utils.py
touch tests/test_main.py
touch docs/README.md

# 3. Add content to a file
echo "# My Project" > docs/README.md
echo "print('Hello, World!')" > src/main.py

# 4. View the content
cat src/main.py
cat docs/README.md

# 5. Copy a file
cp src/main.py src/backup_main.py

# 6. Move/rename a file
mv src/backup_main.py src/main_backup.py

# 7. View the structure
ls -laR

# 8. Clean up
cd ~
rm -r ~/cli-practice
```

---

## Working with Wildcards (Globbing)

Wildcards let you match multiple files:

| Pattern | Matches |
|---------|---------|
| `*` | Any characters (zero or more) |
| `?` | Any single character |
| `[abc]` | Any character in brackets |
| `[a-z]` | Any character in range |
| `[!abc]` | Any character NOT in brackets |

**Examples:**
```bash
# All .txt files
$ ls *.txt

# All files starting with 'test'
$ ls test*

# All files with single character before extension
$ ls ?.txt

# All files starting with a, b, or c
$ ls [abc]*

# All Python files
$ ls *.py

# Copy all .py files to a directory
$ cp *.py /path/to/destination/

# Remove all .tmp files
$ rm *.tmp

# List all files with numbers in name
$ ls *[0-9]*
```

---

## File Information

### file - Determine File Type

```bash
$ file myfile.txt
myfile.txt: ASCII text

$ file image.png
image.png: PNG image data, 800 x 600, 8-bit/color RGB

$ file /bin/bash
/bin/bash: Mach-O 64-bit executable x86_64
```

---

### stat - Detailed File Information

```bash
$ stat myfile.txt
  File: myfile.txt
  Size: 1234       Blocks: 8          IO Block: 4096   regular file
Device: 0,4        Inode: 12345678    Links: 1
Access: (0644/-rw-r--r--)  Uid: (  501/username)   Gid: (   20/   staff)
Access: 2024-01-15 10:00:00.000000000 +0000
Modify: 2024-01-15 09:30:00.000000000 +0000
Change: 2024-01-15 09:30:00.000000000 +0000
 Birth: 2024-01-15 09:00:00.000000000 +0000
```

---

### wc - Word Count

```bash
# Lines, words, characters
$ wc myfile.txt
  10  50  350 myfile.txt

# Just lines
$ wc -l myfile.txt

# Just words
$ wc -w myfile.txt

# Just characters/bytes
$ wc -c myfile.txt

# Multiple files
$ wc -l *.py
```

---

## Finding Files

### find - Search for Files

```bash
# Find by name
$ find /path -name "*.txt"

# Find case-insensitive
$ find /path -iname "*.TXT"

# Find by type (f=file, d=directory)
$ find /path -type f
$ find /path -type d

# Find by size
$ find /path -size +10M    # Greater than 10MB
$ find /path -size -1k     # Less than 1KB

# Find by modification time
$ find /path -mtime -7     # Modified in last 7 days
$ find /path -mtime +30    # Modified more than 30 days ago

# Find and execute command
$ find /path -name "*.tmp" -delete
$ find /path -name "*.py" -exec wc -l {} \;

# Find in current directory
$ find . -name "*.md"
```

---

### locate - Fast File Search

```bash
# Search file database (faster than find)
$ locate myfile.txt

# Case insensitive
$ locate -i MYFILE

# Update the database (may need sudo)
$ sudo updatedb
```

---

## Links

### Hard Links vs Soft Links

```bash
# Create hard link (same file, different name)
$ ln original.txt hardlink.txt

# Create symbolic/soft link (like a shortcut)
$ ln -s original.txt symlink.txt

# View link information
$ ls -l
-rw-r--r--  2 user staff  100 Jan 15 10:00 hardlink.txt
-rw-r--r--  2 user staff  100 Jan 15 10:00 original.txt
lrwxr-xr-x  1 user staff   12 Jan 15 10:00 symlink.txt -> original.txt
```

**Differences:**
| Feature | Hard Link | Soft Link |
|---------|-----------|-----------|
| Points to | Same inode | Path name |
| Works across filesystems | No | Yes |
| Works after original deleted | Yes | No (broken link) |
| Can link directories | No | Yes |

---

## Permissions Quick Reference

```bash
# Change permissions
$ chmod 755 script.sh
$ chmod +x script.sh     # Add execute
$ chmod -w file.txt      # Remove write

# Change owner
$ chown user:group file.txt
```

Permission numbers:
- `4` = read (r)
- `2` = write (w)
- `1` = execute (x)

Common patterns:
- `755` = rwxr-xr-x (executable)
- `644` = rw-r--r-- (regular file)
- `600` = rw------- (private file)

---

## Quick Quiz

1. How do you create nested directories in one command?
2. What's the difference between `cp` and `mv`?
3. How do you view the last 20 lines of a file?
4. What does `rm -rf` do and why is it dangerous?
5. How do you find all `.py` files in a directory?

<details>
<summary>Answers</summary>

1. `mkdir -p parent/child/grandchild`
2. `cp` copies (original remains), `mv` moves/renames (original is gone)
3. `tail -n 20 filename`
4. Forcefully removes directories and all contents without confirmation - dangerous because it's irreversible
5. `find . -name "*.py"` or `ls *.py`

</details>

---

## Summary

| Command | Purpose |
|---------|---------|
| `mkdir` | Create directories |
| `touch` | Create empty files |
| `cat/less/head/tail` | View file contents |
| `cp` | Copy files/directories |
| `mv` | Move/rename files |
| `rm` | Remove files |
| `rmdir` | Remove empty directories |
| `find` | Search for files |
| `file` | Determine file type |
| `wc` | Count lines/words/chars |
| `ln` | Create links |

---

## Practice Exercises

### Exercise 1: File Management
```bash
# Create a test environment
mkdir -p ~/file-practice
cd ~/file-practice

# Create files
touch report.txt data.csv notes.md

# Add content
echo "This is a report" > report.txt
echo "name,age" > data.csv
echo "# My Notes" > notes.md

# Copy and move files
cp report.txt report_backup.txt
mv notes.md documentation.md

# View contents
cat report.txt
head data.csv

# Clean up
cd ~
rm -r ~/file-practice
```

### Exercise 2: Find Challenge
```bash
# Find all .sh files in /usr
find /usr -name "*.sh" 2>/dev/null | head

# Find files modified in the last day
find ~ -mtime -1 -type f

# Find files larger than 1MB in home directory
find ~ -size +1M -type f 2>/dev/null
```

---

**Next Lesson**: Text Processing (grep, sed, awk)
