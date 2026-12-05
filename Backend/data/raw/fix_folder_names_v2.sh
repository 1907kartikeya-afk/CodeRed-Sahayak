#!/bin/bash
# Run this from inside Backend/data/raw
# Fixes folders that were created with Proper Case / spaces instead of
# lowercase-hyphenated slugs, by moving their contents into the correct folder.
# Compatible with bash 3.2 (macOS default) — no associative arrays used.

set -e

pairs="Telangana:telangana
Madhya Pradesh:madhya-pradesh
Haryana:haryana
Gujarat:gujarat
Sikkim:sikkim
Goa:goa
Punjab:punjab
Karnataka:karnataka
Odisha:odisha
Kerala:kerala
Chhattisgarh:chhattisgarh
Tripura:tripura
Mizoram:mizoram
Assam:assam
Meghalaya:meghalaya
Tamil Nadu:tamil-nadu
West Bengal:west-bengal
Uttarakhand:uttarakhand
Uttar Pradesh:uttar-pradesh
Jharkhand:jharkhand
Nagaland:nagaland"

echo "$pairs" | while IFS=':' read -r wrong correct; do
  [ -z "$wrong" ] && continue
  if [ -d "$wrong" ]; then
    mkdir -p "$correct"
    echo "Moving contents of '$wrong' -> '$correct'"
    mv "$wrong"/* "$correct"/ 2>/dev/null || true
    rmdir "$wrong" 2>/dev/null || echo "  (couldn't remove '$wrong' - check if it's empty)"
  else
    echo "Skipping '$wrong' - folder not found (already fixed or named differently)"
  fi
done

echo ""
echo "Done fixing folder names. Verify with: ls"
