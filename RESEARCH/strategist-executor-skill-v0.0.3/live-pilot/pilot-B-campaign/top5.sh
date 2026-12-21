#!/usr/bin/env bash
# top5.sh — the five largest regular files under a directory, by bytes.
#
# Usage (the documented, argument-free invocation):
#   bash /home/z/pilot-b/top5.sh
#
# Optional (used by campaign verification, not needed for daily use):
#   bash /home/z/pilot-b/top5.sh <DIR>     # point the check at another directory
#
# Frozen definition (see /home/z/pilot-b/ledger.md, ENTRY 0):
#   - regular files only, found recursively under the target
#   - hidden files included; directories, symlinks (whatever they point at)
#     and special files (sockets, fifos, devices) excluded
#   - size = file size in bytes (st_size / apparent size — NOT disk blocks)
#   - order: size descending; ties broken by ascending path (byte order,
#     LC_ALL=C); the top 5 are printed as `SIZE<TAB>PATH`, one per line
#   - if the tree ever holds fewer than 5 files, all of them are printed
#
# Read-only: this script never writes anything inside the target tree.
set -euo pipefail
export LC_ALL=C
TARGET="${1:-/home/z/my-project/skills}"
if [ ! -d "$TARGET" ]; then
  echo "top5.sh: not a directory: $TARGET" >&2
  exit 1
fi
find "$TARGET" -type f -printf '%s\t%p\n' | sort -t$'\t' -k1,1nr -k2,2 | awk 'NR<=5'  # reads full stream: no early-exit SIGPIPE race (rung-1 repair, re-test failure exit 141)
