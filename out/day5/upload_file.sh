#!/bin/bash
# Upload one approved file to public_html. Usage: upload_file.sh <creds.env> <local file> <remote path> [replace]
# creds.env (never commit it) holds U, A, R from hosting_files_generate-upload-url.
# Without "replace" an existing remote file is refused. Protected files are always refused.
. "$1"; F="$2"; P="$3"; O=false; [ "$4" = replace ] && O=true
case "$P" in *config.php|*db.php|*umrah-data.js|.ht*|*.py|/*|*..*) echo "REFUSED $P"; exit 2;; esac
N=$(wc -c < "$F"); H=(-H "X-Auth: $A" -H "X-Auth-Rest: $R" -H "Tus-Resumable: 1.0.0")
c=$(curl -s -o /dev/null -w '%{http_code}' -X POST "$U/$P?override=$O" "${H[@]}" -H "Upload-Length: $N" -H "Upload-Offset: 0")
[ "$c" = 201 ] || { echo "FAIL create $c $P"; exit 1; }
o=$(curl -s -D - -o /dev/null -X PATCH "$U/$P?override=$O" "${H[@]}" -H "Content-Type: application/offset+octet-stream" -H "Upload-Offset: 0" --data-binary "@$F" | tr -d '\r' | awk 'tolower($1)=="upload-offset:"{print $2}')
[ "$o" = "$N" ] && echo "OK $P $N" || { echo "FAIL patch offset=$o size=$N $P"; exit 1; }
