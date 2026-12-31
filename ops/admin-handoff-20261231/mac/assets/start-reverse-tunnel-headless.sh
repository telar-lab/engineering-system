#!/bin/bash
set -u
umask 077
HOST="127.0.0.1"
PORT="2222"
KEY="/Users/quy/telar-mac-agent/keys/tunnel_ed25519"
ASKPASS="/Users/quy/telar-mac-agent/headless-launchdaemons/headless-ssh-askpass.sh"
KNOWN="/Users/quy/telar-mac-agent/headless-known_hosts"
LOG="/Users/quy/telar-mac-agent/logs/tunnel-headless.log"
log() { printf '%s %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*" >> "$LOG"; }
log "headless tunnel supervisor started"
if [ ! -r "$KEY" ]; then log "ERROR restricted tunnel key missing: $KEY"; exit 1; fi
KEY_MODE="$(/usr/bin/stat -f '%Lp' "$KEY" 2>/dev/null || echo unknown)"
if [ "$KEY_MODE" != "600" ]; then log "ERROR tunnel key mode is $KEY_MODE (expected 600): $KEY"; exit 1; fi
if [ ! -x "$ASKPASS" ]; then log "ERROR askpass helper missing: $ASKPASS"; exit 1; fi
if [ ! -s "$KNOWN" ]; then log "ERROR pinned known_hosts missing or empty: $KNOWN"; exit 1; fi
if ! /usr/bin/ssh-keygen -lf "$KNOWN" >/dev/null 2>&1; then log "ERROR pinned known_hosts unreadable: $KNOWN"; exit 1; fi
until /usr/bin/nc -z -w 2 "$HOST" "$PORT" >/dev/null 2>&1; do
  log "Ubuntu SSH not ready on $HOST:$PORT; retrying in 5 seconds"
  sleep 5
done
log "Ubuntu SSH reachable on $HOST:$PORT; waiting for Mac MCP 127.0.0.1:18765"
until /usr/bin/nc -z -w 2 127.0.0.1 18765 >/dev/null 2>&1; do
  log "Mac MCP 127.0.0.1:18765 not ready; retrying in 5 seconds"
  sleep 5
done
log "Mac MCP ready; launching restricted reverse tunnel"
export DISPLAY=":0"
export SSH_ASKPASS="$ASKPASS"
exec /usr/bin/ssh -N -T </dev/null \
  -i "$KEY" -p "$PORT" \
  -o IdentitiesOnly=yes -o IdentityAgent=none \
  -o PreferredAuthentications=publickey -o PubkeyAuthentication=yes \
  -o PasswordAuthentication=no -o KbdInteractiveAuthentication=no -o NumberOfPasswordPrompts=0 \
  -o StrictHostKeyChecking=yes -o UserKnownHostsFile="$KNOWN" -o GlobalKnownHostsFile=/dev/null \
  -o BatchMode=no -o ExitOnForwardFailure=yes -o ConnectTimeout=10 -o ConnectionAttempts=1 \
  -o ServerAliveInterval=30 -o ServerAliveCountMax=3 -o TCPKeepAlive=yes \
  -R 127.0.0.1:18766:127.0.0.1:18765 \
  ciadmin@127.0.0.1
