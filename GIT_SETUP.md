# Git Repository Setup Guide

## Initializing the Repository

Follow these steps to set up version control for the Hybrid Kernel Simulation project:

### Step 1: Initialize Git Repository

```bash
cd c:\Vacation-2\Hybrid-Kernel-Simulation
git init
```

This creates a new Git repository in the project directory.

### Step 2: Configure Git (First Time Only)

```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### Step 3: Add All Files

```bash
git add .
```

This stages all project files for commit.

### Step 4: Create Initial Commit

```bash
git commit -m "Initial commit: Hybrid kernel simulation implementation

- Implemented kernel coordination logic
- Created IPC message-passing system
- Developed file service and driver service
- Added user process simulation
- Included comprehensive documentation
- Added test validation procedures"
```

### Step 5: Verify Repository Status

```bash
git status
git log --oneline
```

---

## Recommended Commit History

After initial setup, maintain a clean commit history:

### Example Commit Messages

```bash
# Feature additions
git commit -m "feat: Add network service implementation"

# Bug fixes
git commit -m "fix: Correct error handling in file service"

# Documentation updates
git commit -m "docs: Update technical README with new examples"

# Tests
git commit -m "test: Add validation for device operations"

# Refactoring
git commit -m "refactor: Improve IPC message logging format"
```

---

## Branching Strategy (Optional)

For collaborative development:

```bash
# Create development branch
git checkout -b development

# Create feature branch
git checkout -b feature/network-service

# Merge feature back to development
git checkout development
git merge feature/network-service

# Merge to main when ready
git checkout main
git merge development
```

---

## Remote Repository Setup (Optional)

To push to GitHub/GitLab:

### GitHub

```bash
# Create repository on GitHub first, then:
git remote add origin https://github.com/yourusername/hybrid-kernel-simulation.git
git branch -M main
git push -u origin main
```

### GitLab

```bash
# Create repository on GitLab first, then:
git remote add origin https://gitlab.com/yourusername/hybrid-kernel-simulation.git
git branch -M main
git push -u origin main
```

---

## Files Tracked

The repository will track:
- ✅ All Python source files (`.py`)
- ✅ Documentation files (`.md`)
- ✅ Configuration files (`.gitignore`)
- ❌ Cache files (excluded by `.gitignore`)
- ❌ Output files (excluded by `.gitignore`)

---

## Version Control Best Practices

1. **Commit Often**: Make small, focused commits
2. **Write Clear Messages**: Describe what and why, not how
3. **Review Before Commit**: Use `git diff` to check changes
4. **Keep History Clean**: Don't commit generated files
5. **Use Branches**: Isolate features and experiments

---

## Checking Repository Health

```bash
# View commit history
git log --oneline --graph --all

# Check what files are tracked
git ls-files

# View repository statistics
git log --stat

# Check for uncommitted changes
git status
```

---

## Project Milestones for Version Control

Suggested commits/tags for project milestones:

1. **v0.1.0** - Initial implementation
   ```bash
   git tag -a v0.1.0 -m "Initial working prototype"
   ```

2. **v0.2.0** - Documentation complete
   ```bash
   git tag -a v0.2.0 -m "Complete documentation and tests"
   ```

3. **v1.0.0** - Final submission
   ```bash
   git tag -a v1.0.0 -m "Final project submission"
   ```

View tags:
```bash
git tag -l
```

---

## Collaboration Workflow

For group work:

1. **Clone repository**
   ```bash
   git clone <repository-url>
   ```

2. **Create feature branch**
   ```bash
   git checkout -b feature/your-feature
   ```

3. **Make changes and commit**
   ```bash
   git add .
   git commit -m "feat: Your feature description"
   ```

4. **Push to remote**
   ```bash
   git push origin feature/your-feature
   ```

5. **Create pull request** (on GitHub/GitLab)

6. **Review and merge**

---

## Troubleshooting

### Undo last commit (keep changes)
```bash
git reset --soft HEAD~1
```

### Undo last commit (discard changes)
```bash
git reset --hard HEAD~1
```

### View what changed in a file
```bash
git diff filename.py
```

### Restore a deleted file
```bash
git checkout HEAD -- filename.py
```

---

## Repository Checklist

Before final submission:
- ✅ All code committed
- ✅ Documentation up to date
- ✅ No uncommitted changes (`git status` clean)
- ✅ Meaningful commit messages
- ✅ Tags for major versions
- ✅ README.md at repository root
- ✅ .gitignore properly configured

---

## Quick Reference

```bash
# Most common commands
git status              # Check status
git add .               # Stage all changes
git commit -m "msg"     # Commit with message
git log --oneline       # View history
git diff                # See changes
git push                # Push to remote
git pull                # Pull from remote
```

---

## Conclusion

Following these guidelines will create a professional version control history for your project, demonstrating good software engineering practices.
