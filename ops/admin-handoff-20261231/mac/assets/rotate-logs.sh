#!/bin/bash
set -u
umask 077

LOGDIR="${TELAR_LOG_DIR:-/Users/quy/telar-mac-agent/logs}"
MAX_LOG_BYTES="${TELAR_MAX_LOG_BYTES:-5242880}"
MAX_AUDIT_BYTES="${TELAR_MAX_AUDIT_BYTES:-10485760}"
KEEP_BYTES="${TELAR_KEEP_LOG_BYTES:-1048576}"

rotate_file() {
  local file="$1" keep_bytes="$2"
  [ -f "$file" ] || return 0
  local size
  size="$(stat -f%z "$file" 2>/dev/null || echo 0)"
  if [ "$size" -gt "$MAX_LOG_BYTES" ]; then
    local tmp="${file}.tmp.$$"
    if tail -c "$keep_bytes" "$file" > "$tmp" 2>/dev/null; then
      cat "$tmp" > "$file" 2>/dev/null || true
    fi
    rm -f "$tmp"
  fi
}

for f in "$LOGDIR"/*.log "$LOGDIR"/*.out "$LOGDIR"/*.err; do
  [ -f "$f" ] || continue
  rotate_file "$f" "$KEEP_BYTES"
done

audit="$LOGDIR/command-audit.jsonl"
if [ -f "$audit" ] && [ "$(stat -f%z "$audit" 2>/dev/null || echo 0)" -gt "$MAX_AUDIT_BYTES" ]; then
  tmp="${audit}.tmp.$$"
  if tail -n 5000 "$audit" > "$tmp" 2>/dev/null; then
    cat "$tmp" > "$audit" 2>/dev/null || true
  fi
  rm -f "$tmp"
fi
exit 0
