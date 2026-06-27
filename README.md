# Question 5: Git Branching Demonstration

**Name**: S Deeksha  
**Course**: BTech in CSE AIML  

## Aim
To demonstrate Git branching by creating 5 branches and visualizing the branching workflow.

## Branching Diagram



## Procedure
1. Initialized repo `branches` with `main.py` turtle graphics program
2. Created 5 branches: `feature/login`, `feature/ui`, `bugfix/header`, `hotfix/crash`, `release/v1.0`
3. Switched to `feature/login`, added `login.txt` and committed
4. Switched back to `main` - `login.txt` not present, proving branch isolation
5. Merged `feature/login` into `main`
6. Verified all commits using `git log --graph`

## Key Commands
1. `git branch <name>` - Create new branch
2. `git checkout <name>` - Switch to branch
3. `git branch` - List all branches
4. `git merge <name>` - Merge branch into current branch
5. `git log --oneline --graph` - Visualize branch history

## Observation
- Each branch maintains independent commit history
- Files created on one branch don't appear on others until merged
- `main` branch acts as the stable trunk
- Branching allows parallel development without conflicts

## Result
Successfully created 5 branches. Demonstrated isolation of branches and merging. The Python turtle program visually shows 5 branches stemming from main.

## Conclusion
Git branches enable multiple lines of development. Changes in feature branches don't affect `main` until merged. This workflow is essential for team collaboration and feature development.
