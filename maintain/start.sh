#!/usr/bin/env bash
# The starter: run by a timer on this machine. Looks at the latest finished run of the
# check on main and, if it failed, starts one maintain run for it. See README.md.
#
# Everything personal lives outside the repository, in $XDG_CONFIG_HOME/workflow-maintain
# (by default ~/.config/workflow-maintain), created by the user:
#   config     KEY=VALUE lines, read as text, never run: GH_REPO (owner/name), PATTERNS
#              (personal patterns file); optional REMOTE, PER_RUN_USD, DAILY_USD,
#              WORKFLOW_FILE, PR_MODE
#   token      the long-lived token from `claude setup-token`, mode 600, nothing else
#   off        if this file exists, the starter does nothing (the off switch)
#   auth-failed  written when the token was rejected; nothing runs until it is removed
# Exit: 0 nothing to do, off, refused or a draft; 1 a stop note; 3 token rejected or
# missing; 4 a passing error, tried again next time; 5 a crash, or the sandbox cannot run;
# 6 configuration or tools missing.
set -euo pipefail
umask 077

conf="${XDG_CONFIG_HOME:-$HOME/.config}/workflow-maintain"
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PATH="$HOME/.local/bin:$PATH"

say() { printf 'workflow-maintain: %s\n' "$*"; }

if [ -e "$conf/off" ]; then
    say "off ($conf/off exists). Nothing done."
    exit 0
fi
if [ -e "$conf/auth-failed" ]; then
    say "stopped: the last run could not log in ($(head -c 300 "$conf/auth-failed"))."
    say "Make a new token with 'claude setup-token', save it to $conf/token, then remove $conf/auth-failed."
    exit 3
fi
if [ ! -f "$conf/config" ]; then
    say "no $conf/config. See maintain/README.md, 'Turning the starter on'."
    exit 6
fi
GH_REPO="" PATTERNS="" REMOTE="" PER_RUN_USD=2 DAILY_USD=4 WORKFLOW_FILE=check.yml PR_MODE=gh
while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in ''|'#'*) continue ;; esac
    key="${line%%=*}" value="${line#*=}"
    case "$key" in
        GH_REPO|PATTERNS|REMOTE|PER_RUN_USD|DAILY_USD|WORKFLOW_FILE|PR_MODE) printf -v "$key" '%s' "$value" ;;
        *) say "unknown line in $conf/config: $key. Nothing done."; exit 6 ;;
    esac
done < "$conf/config"
for number in "$PER_RUN_USD" "$DAILY_USD"; do
    [[ "$number" =~ ^[0-9]+(\.[0-9]+)?$ ]] || { say "'$number' is not a number of USD (use a dot). Nothing done."; exit 6; }
done
[[ "$GH_REPO" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || { say "GH_REPO must be owner/name in $conf/config. Nothing done."; exit 6; }
[ -n "$PATTERNS" ] || { say "PATTERNS is not set in $conf/config. Nothing done."; exit 6; }
case "$PR_MODE" in gh|file) ;; *) say "PR_MODE is gh or file. Nothing done."; exit 6 ;; esac
REMOTE="${REMOTE:-https://github.com/$GH_REPO.git}"

token="$conf/token"
if [ ! -f "$token" ]; then
    say "no token at $token. Run 'claude setup-token' yourself, save only the token in that"
    say "file and 'chmod 600' it. Nothing done."
    exit 3
fi
mode="$(stat -c %a "$token")"
if [ "$(stat -c %u "$token")" != "$(id -u)" ] || { [ "$mode" != 600 ] && [ "$mode" != 400 ]; }; then
    say "$token must belong to you and have mode 600 or 400 (it is $mode). Nothing done."
    exit 3
fi
CLAUDE_CODE_OAUTH_TOKEN="$(tr -d '[:space:]' < "$token")"
if [ -z "$CLAUDE_CODE_OAUTH_TOKEN" ]; then
    say "$token is empty. Nothing done."
    exit 3
fi
export CLAUDE_CODE_OAUTH_TOKEN
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN

if [ ! -s "$PATTERNS" ]; then
    say "no personal patterns at $PATTERNS: nothing could be pushed. Nothing done."
    exit 6
fi
for tool in claude gh git python3 docker; do
    command -v "$tool" >/dev/null || { say "$tool is not on PATH. Nothing done."; exit 6; }
done

latest="$(timeout 120 gh run list --repo "$GH_REPO" --workflow "$WORKFLOW_FILE" --branch main --event push \
          --status completed --limit 1 --json databaseId,conclusion \
          --jq '.[0] | "\(.databaseId) \(.conclusion)"')" || {
    say "could not read the runs of $GH_REPO with gh (is gh logged in?). Nothing done."
    exit 4
}
read -r run_id conclusion <<< "$latest"
if [ -z "${run_id:-}" ] || [ "$conclusion" != failure ]; then
    say "latest finished check on main: ${run_id:-none} ${conclusion:-}. Nothing to do."
    exit 0
fi

set +e
python3 "$here/run.py" --source "gh:$run_id" --gh-repo "$GH_REPO" --remote "$REMOTE" \
    --pr-mode "$PR_MODE" --patterns "$PATTERNS" \
    --per-run-usd "$PER_RUN_USD" --daily-usd "$DAILY_USD"
code=$?
set -e
notify() { command -v notify-send >/dev/null && notify-send "Maintain loop" "$1" 2>/dev/null || true; }
case $code in
    0) say "run $run_id: a draft was handed over."; notify "Run $run_id: a draft is waiting." ;;
    1) say "run $run_id: stopped with a note."; notify "Run $run_id: stopped with a note." ;;
    2) say "run $run_id: not started (see the line above)."; code=0 ;;
    3) say "run $run_id: the token was rejected. Stopping until it is renewed."
       date -Iseconds > "$conf/auth-failed"; notify "The maintain token was rejected." ;;
    4) say "run $run_id: a passing error; tried again next time." ;;
    *) say "run $run_id: crashed or could not start (exit $code)."; notify "Run $run_id crashed." ;;
esac
exit "$code"
