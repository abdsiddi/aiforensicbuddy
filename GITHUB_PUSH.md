# Push AiForensicbuddy to GitHub (abdsiddi)

## What you need (one-time)

1. **Git for Windows** — https://git-scm.com/download/win  
   During install, enable “Git from the command line”.

2. **GitHub login** — account: **abdsiddi** (muhammad.abdullah.siddiqu@gmail.com)

3. **Auth method** (pick one):
   - **GitHub Desktop** (easiest): https://desktop.github.com — sign in as abdsiddi, add this folder, publish repo.
   - **Or** Personal Access Token: GitHub → Settings → Developer settings → Tokens → classic token with `repo` scope. Use token as password when `git push` asks.

I **cannot** push using only your email/username — GitHub requires you to sign in on your PC (token, Desktop, or browser).

## Repo name suggestion

`aiforensicbuddy` (public or private — your choice)

## Commands (after Git is installed)

Open PowerShell in this folder:

```powershell
cd "c:\Users\jj\Videos\seperate files proj ai-20251231T150541Z-1-001\seperate files proj ai"

git init
git config user.email "muhammad.abdullah.siddiqu@gmail.com"
git config user.name "abdsiddi"

git add .
git commit -m "Add AiForensicbuddy web app and Railway deploy config"

git branch -M main
git remote add origin https://github.com/abdsiddi/aiforensicbuddy.git
git push -u origin main
```

If the repo does not exist yet, create it first: https://github.com/new → name `aiforensicbuddy` → do **not** add README (empty repo).

## Must be in the repo for Railway

- `rf_cctv_model.pkl` (~0.2 MB) ✓
- `Dockerfile`, `railway.toml`
- `aiforensicbuddy/` backend + frontend source

## Railway (after push)

1. https://railway.app → Login with GitHub  
2. New Project → Deploy from GitHub → `abdsiddi/aiforensicbuddy`  
3. Wait for Docker build → open the generated URL
