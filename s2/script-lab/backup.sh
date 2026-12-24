
#!/usr/bin/env bash
set -u

mkdir -p backup || exit 1
count=0

for file in *.txt; do
    [ -f "$file" ] || continue

    if [ -e "backup/$file" ]; then
        echo "Skipped: $file"
    elif cp "$file" backup/; then
        echo "Copied: $file"
        count=$((count + 1))
    fi
done

echo "Files copied: $count"

