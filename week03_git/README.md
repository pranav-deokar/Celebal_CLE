# Week 3 – Git and GitHub
Create an empty repository named `CLE-Big-Data-EDW` on GitHub (no initial README). From the extracted project folder in VS Code PowerShell, run:

```powershell
git init -b main
git add .gitignore .dockerignore README.md requirements.txt Dockerfile compose.yaml start.ps1 run_all.py pyproject.toml data/README.md outputs/README.md week01_sql week02_python week03_git
git commit -m "Add SQL and Python ingestion assignments"
$repo = Read-Host 'Paste empty GitHub repository HTTPS URL'
git remote add origin $repo
git push -u origin main
git switch -c feature/modular-ingestion
git add week04_design week05_modelling week06_databricks
git commit -m "Add modular ingestion, star schema and Databricks exercises"
git push -u origin feature/modular-ingestion
```

Open GitHub > Compare & pull request > base main, compare feature/modular-ingestion. Review the diff and create the PR; after approval (if required), merge it. Save the real PR URL. For the peer-review task, ask another intern for their PR; review Files changed and submit a genuine comment or approval. A self-review is not peer review.

## Conflict practice after the first PR is merged
Run the following in PowerShell. This creates a real controlled conflict on a separate practice branch, without modifying assignment code.

```powershell
git switch main
git pull --ff-only origin main
git switch -c practice/conflict-base
'Source: NYC TLC' | Set-Content conflict-demo.txt
git add conflict-demo.txt
git commit -m "Add conflict practice note"
git switch -c practice/conflict-feature
'Source: NYC TLC API' | Set-Content conflict-demo.txt
git commit -am "Clarify API source"
git switch practice/conflict-base
'Source: NYC TLC public records' | Set-Content conflict-demo.txt
git commit -am "Clarify public source"
git merge practice/conflict-feature
```
The merge should report a conflict. Capture the actual error, then run:

```powershell
'Source: NYC TLC public records and API' | Set-Content conflict-demo.txt
git add conflict-demo.txt
git commit -m "Resolve source description merge conflict"
git push -u origin practice/conflict-base
```
Open a PR from practice/conflict-base into main if the mentor wants the practice evidence in main. Verify `git status` and `.gitignore` before pushing. Never upload `.env`, tokens, raw datasets or credentials.
