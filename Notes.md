# Project Notes: Errors and Fixes

## Day 1
- **Error:** Docker Desktop showed "WSL not installed."
  **Fix:** Ran `wsl --install` in admin PowerShell, restarted, then Docker worked.
- **Error:** `ssh-keygen: Too many arguments`
  **Cause:** Used lowercase `-c` instead of uppercase `-C`. Linux flags are case-sensitive.
- **Mistake:** Added a space in `cat ~/.ssh/id_ed25519 .pub`, which printed the private key.
  **Fix:** Regenerated the key. Only the `.pub` file is ever shared.
- **Error:** `code.` command not found
  **Cause:** Missing space. It should be `code .`

## Day 2
- **Error:** `[200~` characters and `command not found` after pasting.
  **Cause:** Bracketed paste in the terminal.
  **Fix:** Typed commands manually / disabled bracketed paste.
- **Error:** `docker: command not found` in Git Bash.
  **Cause:** Docker Desktop not running / terminal opened before it started.
  **Fix:** Started Docker Desktop and reopened the terminal.

## Day 3
- **Error:** `service "db" is not running`
  **Cause:** Ctrl+C stopped the whole compose stack.
  **Fix:** Used `docker compose up -d` to run in the background.

## Day 4
- CI workflow runs tests and builds the Docker image on every push and pull request.
- Deliberately broke 2 tests on a branch. CI failed at "Run unit tests" and skipped the Docker build. After fixing, the check passed and I merged.