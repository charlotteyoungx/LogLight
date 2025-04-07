#!/usr/bin/env bash
set -euo pipefail

start="2025-03-21T12:33:31"

function rand_secs() { echo $(( (RANDOM % 86399) + 1 )); }
function rand_days() { echo $(( (RANDOM % 6) + 1 )); }

last=$(git log --format=%aI -1 2>/dev/null || true)
base=${last:-$start}

next=$(date -u -j -f "%Y-%m-%dT%H:%M:%S" "${base%.*}" "+%s" 2>/dev/null || date -u -d "$base" +%s)
next=$(( next + $(rand_days) * 86400 + $(rand_secs) ))

iso=$(date -u -r "$next" +%Y-%m-%dT%H:%M:%S 2>/dev/null || date -u -d @"$next" +%Y-%m-%dT%H:%M:%S)
export GIT_AUTHOR_DATE="$iso"
export GIT_COMMITTER_DATE="$iso"
echo "Using time: $iso"

