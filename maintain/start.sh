#!/usr/bin/env bash
# The starter: run by a timer on this machine. Looks at the latest finished run of the
# check on main and, if it failed, starts one maintain run for it. See README.md.
#
# Everything personal lives outside the repository, in $XDG_CONFIG_HOME/workflow-maintain
# (by default ~/.config/workflow-maintain), created by the user:
#   config     shell variables: GH_REPO (owner/name), PATTERNS (personal patterns file);
#              optional REMOTE, PER_RUN_USD, DAILY_USD, WORKFLOW_FILE, PR_MODE
#   token      the long-lived token from `claude setup-token`, mode 600, nothing else
#   off        if this file exists, the starter does nothing (the off switch)
#   auth-failed  written when the token was rejected; nothing runs until it is removed
set -euo pipefail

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
    exit 1
fi
if [ ! -f "$conf/config" ]; then
    say "no $conf/config. See maintain/README.md, 'Turning the starter on'."
    exit 1
fi
# shellcheck source=/dev/null
. "$conf/config"
: "${GH_REPO:?GH_REPO is not set in $conf/config}"
: "${PATTERNS:?PATTERNS is not set in $conf/config}"
REMOTE="${REMOTE:-https://github.com/$GH_REPO.git}"
PER_RUN_USD="${PER_RUN_USD:-2}"
DAILY_USD="${DAILY_USD:-4}"
WORKFLOW_FILE="${WORKFLOW_FILE:-check.yml}"
PR_MODE="${PR_MODE:-gh}"

token="$conf/token"
if [ ! -f "$token" ]; then
    say "no token at $token. Run 'claude setup-token' yourself, save only the token in that"
    say "file and 'chmod 600' it. Nothing done."
    exit 1
fi
mode="$(stat -c %a "$token")"
if [ "$(stat -c %u "$token")" != "$(id -u)" ] || { [ "$mode" != 600 ] && [ "$mode" != 400 ]; }; then
    say "$token must belong to you and have mode 600 or 400 (it is $mode). Nothing done."
    exit 1
fi
CLAUDE_CODE_OAUTH_TOKEN="$(tr -d '[:space:]' < "$token")"
if [ -z "$CLAUDE_CODE_OAUTH_TOKEN" ]; then
    say "$token is empty. Nothing done."
    exit 1
fi
export CLAUDE_CODE_OAUTH_TOKEN
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN

if [ ! -s "$PATTERNS" ]; then
    say "no personal patterns at $PATTERNS: nothing could be pushed. Nothing done."
    exit 1
fi
for tool in claude gh git python3; do
    command -v "$tool" >/dev/null || { say "$tool is not on PATH. Nothing done."; exit 1; }
done

latest="$(gh run list --repo "$GH_REPO" --workflow "$WORKFLOW_FILE" --branch main --event push \
          --status completed --limit 1 --json databaseId,conclusion \
          --jq '.[0] | "\(.databaseId) \(.conclusion)"')" || {
    say "could not read the runs of $GH_REPO with gh (is gh logged in?). Nothing done."
    exit 1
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
case $code in
    0) say "run $run_id: a draft was handed over." ;;
    1) say "run $run_id: stopped with a note." ;;
    2) say "run $run_id: not started (see the line above)."; code=0 ;;
    3) say "run $run_id: the token was rejected. Stopping until it is renewed."
       date -Iseconds > "$conf/auth-failed" ;;
esac
exit "$code"
