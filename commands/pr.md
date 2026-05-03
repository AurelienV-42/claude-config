---
description: Push the current branch and open a pull request with a generated title and body. Uses gh CLI.
---

# /pr

> Push the current branch and open a GitHub pull request.

## Input

Optional argument: target branch (default: `main`).

## Workflow

1. Run these in parallel:
   - `git status --short` — confirm a clean / staged-and-committed working tree.
   - `git diff [base-branch]...HEAD` — full diff vs base.
   - `git log [base-branch]..HEAD --oneline` — commits in the branch.
   - `git branch --show-current` — current branch name.
   - `git remote -v` — confirm remote exists.
2. If working tree has uncommitted changes, abort and tell the user to `/commit` first.
3. If branch has no upstream, push with `git push -u origin <branch>`.
4. If branch is behind upstream, abort and ask the user to pull/rebase first.
5. Analyze ALL commits in the branch (not just the latest) to draft:
   - **Title** (under 70 chars, imperative, no trailing period)
   - **Summary** (1-3 bullets, focused on the *why*)
   - **Test plan** (markdown checklist of how to verify)
6. Open the PR via `gh pr create` with HEREDOC body. Pass `--base <target>` if argument was given.
7. Print the PR URL.

## PR Template

```bash
gh pr create --title "<title>" --body "$(cat <<'EOF'
## Summary
- <bullet 1>
- <bullet 2>

## Test plan
- [ ] <step 1>
- [ ] <step 2>
EOF
)"
```

## Rules

- NEVER force push, even if the user asks unless they explicitly insist a second time
- NEVER push to `main` / `master` directly
- Title under 70 chars; details belong in the body
- Look at every commit in the branch, not just HEAD
- No "🤖 Generated with Claude Code" footer, no Co-Authored-By
- If `gh` is not installed or not authenticated, abort with a clear message
- If a PR already exists for this branch, print its URL and skip creation
