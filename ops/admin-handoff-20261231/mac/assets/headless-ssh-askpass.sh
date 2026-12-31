#!/bin/sh
# Reads the dedicated tunnel key passphrase from the System keychain.
# Requires admin-created item com.telar.headless-tunnel for account quy.
set -eu
umask 077
PATH=/usr/bin:/bin:/usr/sbin:/sbin
export PATH
exec /usr/bin/security find-generic-password -a quy -s com.telar.headless-tunnel -w /Library/Keychains/System.keychain
