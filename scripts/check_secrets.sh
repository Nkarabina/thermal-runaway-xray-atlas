#!/usr/bin/env bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

# İndeksteki tüm metin dosyalarını tara. Eşleşen değerleri ekrana basma.
tokens='sk-[[:alnum:]_-]+|AKIA[A-Z0-9]+|ghp_[[:alnum:]_]+|github_pat_[[:alnum:]_]+'
assignments="(api_key|password)[[:space:]]*="
private_key='-----BEGIN ([A-Z0-9]+ )*PRIVATE KEY-----'

if git grep --cached -nIz -iE -e "$tokens" -e "$assignments" -e "$private_key" -- |
    awk -F '\0' '{print $1 ":" $2}'; then
    exit 1
else
    status=$?
    if [[ $status != 1 ]]; then exit "$status"; fi
fi
echo temiz
