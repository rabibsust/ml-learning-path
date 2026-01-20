# Lesson 3: Text Processing

## Introduction

Text processing is one of the most powerful aspects of the command line. These tools let you search, filter, transform, and analyze text data efficiently.

---

## grep - Search Text Patterns

`grep` searches for patterns in files. It's one of the most useful commands!

### Basic Usage

```bash
# Search for a pattern in a file
$ grep "error" logfile.txt

# Search in multiple files
$ grep "error" *.log

# Search recursively in directories
$ grep -r "error" /var/log/

# Case-insensitive search
$ grep -i "ERROR" logfile.txt

# Show line numbers
$ grep -n "error" logfile.txt

# Count matches
$ grep -c "error" logfile.txt
```

### Common Flags

| Flag | Description |
|------|-------------|
| `-i` | Case-insensitive |
| `-n` | Show line numbers |
| `-r` | Recursive search |
| `-l` | Show only filenames |
| `-c` | Count matches |
| `-v` | Invert match (show non-matching lines) |
| `-w` | Match whole words only |
| `-A n` | Show n lines after match |
| `-B n` | Show n lines before match |
| `-C n` | Show n lines around match (context) |

### Examples

```bash
# Show lines NOT containing "error"
$ grep -v "error" logfile.txt

# Show 3 lines before and after match
$ grep -C 3 "exception" logfile.txt

# Find files containing a pattern
$ grep -l "TODO" *.py

# Match whole word only
$ grep -w "the" document.txt  # Won't match "there" or "other"

# Count errors in all log files
$ grep -c "error" *.log
```

### Regular Expressions

```bash
# Basic regex
$ grep "^Start" file.txt     # Lines starting with "Start"
$ grep "end$" file.txt       # Lines ending with "end"
$ grep "a.b" file.txt        # a, any character, b

# Extended regex (-E)
$ grep -E "error|warning" file.txt    # error OR warning
$ grep -E "[0-9]+" file.txt           # One or more digits
$ grep -E "^[A-Z]" file.txt           # Lines starting with uppercase

# Perl regex (-P) - more powerful
$ grep -P "\d{3}-\d{4}" file.txt      # Phone pattern like 555-1234
```

---

## Pipes and Redirection

### Pipes ( | )

Send output of one command to another:

```bash
# Find error lines and count them
$ cat logfile.txt | grep "error" | wc -l

# List files and search for pattern
$ ls -la | grep ".py"

# Show running Python processes
$ ps aux | grep python

# Sort and show unique values
$ cat data.txt | sort | uniq
```

### Redirection

```bash
# Redirect output to file (overwrite)
$ echo "Hello" > file.txt

# Redirect output to file (append)
$ echo "World" >> file.txt

# Redirect errors to file
$ command 2> errors.txt

# Redirect both output and errors
$ command > output.txt 2>&1

# Redirect output and errors to different files
$ command > output.txt 2> errors.txt

# Discard output
$ command > /dev/null

# Discard errors
$ command 2>/dev/null
```

---

## sort - Sort Lines

```bash
# Sort alphabetically
$ sort names.txt

# Sort in reverse
$ sort -r names.txt

# Sort numerically
$ sort -n numbers.txt

# Sort by specific column (delimiter is space)
$ sort -k2 data.txt

# Sort by column with custom delimiter
$ sort -t',' -k2 data.csv

# Sort uniquely (remove duplicates while sorting)
$ sort -u names.txt

# Sort by human-readable numbers (1K, 2M, 3G)
$ sort -h sizes.txt
```

---

## uniq - Filter Duplicate Lines

```bash
# Remove adjacent duplicates (requires sorted input!)
$ sort file.txt | uniq

# Count occurrences
$ sort file.txt | uniq -c

# Show only duplicates
$ sort file.txt | uniq -d

# Show only unique (non-duplicate) lines
$ sort file.txt | uniq -u

# Ignore case when comparing
$ sort file.txt | uniq -i
```

---

## cut - Extract Columns

```bash
# Cut by character position
$ cut -c1-10 file.txt         # Characters 1-10
$ cut -c1,5,10 file.txt       # Characters 1, 5, and 10

# Cut by delimiter and field
$ cut -d',' -f1 data.csv      # First field, comma-delimited
$ cut -d':' -f1,3 passwd      # Fields 1 and 3, colon-delimited
$ cut -d',' -f2-4 data.csv    # Fields 2 through 4

# Example: Extract usernames from /etc/passwd
$ cut -d':' -f1 /etc/passwd
```

---

## awk - Pattern Processing

`awk` is a powerful text processing language.

### Basic Syntax

```bash
$ awk 'pattern { action }' file
```

### Common Examples

```bash
# Print specific columns (space-delimited by default)
$ awk '{print $1}' file.txt          # First column
$ awk '{print $1, $3}' file.txt      # First and third columns
$ awk '{print $NF}' file.txt         # Last column

# Custom delimiter
$ awk -F',' '{print $1}' data.csv

# With pattern matching
$ awk '/error/ {print $0}' logfile.txt

# Print line numbers
$ awk '{print NR, $0}' file.txt

# Calculate sum of a column
$ awk '{sum += $1} END {print sum}' numbers.txt

# Calculate average
$ awk '{sum += $1; count++} END {print sum/count}' numbers.txt

# Filter by condition
$ awk '$3 > 100 {print $1, $3}' data.txt

# Print lines longer than 80 characters
$ awk 'length > 80' file.txt
```

### Built-in Variables

| Variable | Meaning |
|----------|---------|
| `$0` | Entire line |
| `$1, $2...` | Field 1, 2, etc. |
| `NF` | Number of fields |
| `NR` | Record (line) number |
| `FS` | Field separator |
| `RS` | Record separator |

---

## sed - Stream Editor

`sed` transforms text line by line.

### Basic Substitution

```bash
# Replace first occurrence on each line
$ sed 's/old/new/' file.txt

# Replace all occurrences on each line
$ sed 's/old/new/g' file.txt

# Case-insensitive replace
$ sed 's/old/new/gi' file.txt

# Replace in place (modify file)
$ sed -i 's/old/new/g' file.txt

# Replace with backup
$ sed -i.bak 's/old/new/g' file.txt
```

### More sed Operations

```bash
# Delete lines containing pattern
$ sed '/pattern/d' file.txt

# Delete line 5
$ sed '5d' file.txt

# Delete lines 5-10
$ sed '5,10d' file.txt

# Print only lines containing pattern
$ sed -n '/pattern/p' file.txt

# Insert line before pattern
$ sed '/pattern/i\New line before' file.txt

# Append line after pattern
$ sed '/pattern/a\New line after' file.txt

# Multiple commands
$ sed -e 's/foo/bar/g' -e 's/baz/qux/g' file.txt
```

---

## tr - Translate Characters

```bash
# Convert lowercase to uppercase
$ echo "hello" | tr 'a-z' 'A-Z'
HELLO

# Convert uppercase to lowercase
$ echo "HELLO" | tr 'A-Z' 'a-z'
hello

# Delete characters
$ echo "hello 123 world" | tr -d '0-9'
hello  world

# Squeeze repeated characters
$ echo "hellooooo" | tr -s 'o'
helo

# Replace characters
$ echo "hello" | tr 'aeiou' '12345'
h2ll4

# Delete all non-printable characters
$ tr -cd '[:print:]' < file.txt
```

---

## xargs - Build Command Arguments

Execute commands with arguments from stdin:

```bash
# Delete all .tmp files
$ find . -name "*.tmp" | xargs rm

# With confirmation
$ find . -name "*.tmp" | xargs -p rm

# Handle filenames with spaces
$ find . -name "*.tmp" -print0 | xargs -0 rm

# Run command for each input
$ cat urls.txt | xargs -n1 curl -O

# Parallel execution
$ cat files.txt | xargs -P4 -I{} process {}
```

---

## Practical Examples

### Example 1: Log Analysis

```bash
# Count errors by type
$ grep "ERROR" app.log | cut -d':' -f2 | sort | uniq -c | sort -rn

# Find most common error messages
$ grep "ERROR" app.log | awk '{print $4}' | sort | uniq -c | sort -rn | head

# Show errors from the last hour
$ grep "ERROR" app.log | grep "$(date +%H):"
```

### Example 2: CSV Processing

```bash
# Extract and sort by column
$ cut -d',' -f3 data.csv | sort -n | tail -10

# Calculate average of column 2
$ awk -F',' '{sum += $2; count++} END {print sum/count}' data.csv

# Filter rows where column 3 > 100
$ awk -F',' '$3 > 100' data.csv

# Convert CSV to TSV
$ sed 's/,/\t/g' data.csv
```

### Example 3: Code Analysis

```bash
# Count lines of code in Python files
$ find . -name "*.py" | xargs wc -l

# Find TODO comments
$ grep -r "TODO" --include="*.py" .

# Find functions in Python files
$ grep -h "def " *.py | sort | uniq

# Find all imports
$ grep -h "^import\|^from" *.py | sort | uniq
```

### Example 4: Data Extraction

```bash
# Extract IP addresses from log
$ grep -oE '[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}' access.log | sort | uniq -c | sort -rn

# Extract email addresses
$ grep -oE '[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}' file.txt

# Extract URLs
$ grep -oE 'https?://[^ ]+' file.txt
```

---

## Quick Quiz

1. How do you search for "error" case-insensitively in all .log files?
2. What does `grep -v` do?
3. How do you count unique lines in a file?
4. What's the difference between `>` and `>>`?
5. How do you replace all occurrences of "foo" with "bar" in a file?

<details>
<summary>Answers</summary>

1. `grep -i "error" *.log`
2. Inverts the match - shows lines that DON'T match
3. `sort file.txt | uniq -c`
4. `>` overwrites, `>>` appends
5. `sed 's/foo/bar/g' file.txt` or `sed -i 's/foo/bar/g' file.txt` for in-place

</details>

---

## Command Pipeline Cheat Sheet

```bash
# Pattern: input | filter | transform | output

# Count unique words
$ cat file.txt | tr ' ' '\n' | sort | uniq -c | sort -rn

# Process CSV
$ cat data.csv | cut -d',' -f2 | sort | uniq -c

# Filter and format logs
$ grep "ERROR" log.txt | awk '{print $1, $4}' | sort

# Find large files
$ find . -type f -exec du -h {} \; | sort -rh | head
```

---

## Summary

| Command | Purpose |
|---------|---------|
| `grep` | Search for patterns |
| `sort` | Sort lines |
| `uniq` | Remove duplicates |
| `cut` | Extract columns |
| `awk` | Pattern processing |
| `sed` | Stream editing |
| `tr` | Character translation |
| `xargs` | Build command arguments |
| `\|` | Pipe output |
| `>` / `>>` | Redirect output |

---

## Practice Exercises

### Exercise 1: Log Processing
```bash
# Create a sample log file
cat > sample.log << 'EOF'
2024-01-15 10:00:00 INFO Starting application
2024-01-15 10:00:01 DEBUG Loading configuration
2024-01-15 10:00:02 ERROR Database connection failed
2024-01-15 10:00:03 WARN Retrying connection
2024-01-15 10:00:04 INFO Connection established
2024-01-15 10:00:05 ERROR File not found: config.yaml
2024-01-15 10:00:06 INFO Processing request
2024-01-15 10:00:07 DEBUG Query executed
2024-01-15 10:00:08 ERROR Timeout exception
EOF

# Practice: Count ERROR lines
grep -c "ERROR" sample.log

# Practice: Show only ERROR messages
grep "ERROR" sample.log | cut -d' ' -f4-

# Practice: Count by log level
awk '{print $3}' sample.log | sort | uniq -c
```

### Exercise 2: Data Processing
```bash
# Create sample data
cat > data.csv << 'EOF'
name,age,city
Alice,25,New York
Bob,30,Los Angeles
Charlie,35,Chicago
Diana,28,Houston
Eve,32,Phoenix
EOF

# Extract names
cut -d',' -f1 data.csv | tail -n +2

# Sort by age
tail -n +2 data.csv | sort -t',' -k2 -n

# Filter age > 30
awk -F',' 'NR>1 && $2>30 {print $1,$2}' data.csv
```

---

**Next Lesson**: Git Basics
