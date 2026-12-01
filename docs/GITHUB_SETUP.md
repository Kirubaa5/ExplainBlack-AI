# GitHub Setup & Remote Instructions

The intended remote repository supplied by the user is `https://github.com/Kirubaa5/ExplainBlack-AI.git`.

## Local Status
- Repository initialized locally at `D:\Explain back AI\explainback-ai`.
- Active branch: `docs/phase-0`.
- Remote added: `origin -> https://github.com/Kirubaa5/ExplainBlack-AI.git`.

## Publishing Steps (Run in PowerShell when authenticated)
If GitHub CLI (`gh`) or credential manager is configured, push the foundation work with:
```powershell
git push -u origin docs/phase-0
```

If authentication prompts or permission boundaries require manual intervention, create the private remote repository `ExplainBlack-AI` on GitHub and push the branch. Ensure no `.env` files or API secrets are ever committed.
