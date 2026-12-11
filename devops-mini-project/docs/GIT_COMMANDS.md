# Git Bash Commands Reference (In Sequence)

Below are the Git Bash commands used in sequence for this DevOps Mini Project, with comments explaining each step.

```bash
# 1. Check the current working directory and repository status
pwd
git status

# 2. Check the current branch name
git branch

# 3. Stage all newly created DevOps project files (app, tests, Docker, CI/CD, monitoring, docs)
git add devops-mini-project/ .github/workflows/ci-cd.yml

# 4. Verify which files are staged for commit
git status

# 5. Commit the staged files with a descriptive commit message
git commit -m "Add end-to-end DevOps mini project (Flask API, pytest, Docker, CI/CD, monitoring, docs)"

# 6. View the recent commit history to confirm the commit was recorded
git log -n 3 --oneline

# 7. (Optional) Push to remote repository if 'origin' is configured
# git push -u origin main
```
