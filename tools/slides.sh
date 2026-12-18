#!/bin/bash
# Photo Reel source clip: 3 s slow zoom per photo, subject kept ABOVE the reel.py text (photo fills the top 1300 px, black below).
# Usage: bash slides.sh out.mp4 "photo.jpg|x_fraction" ...   x_fraction 0 = left edge, 0.5 = centre, 1 = right edge
set -e
out=$1; shift; t=$(mktemp -d); i=0
for a in "$@"; do
  ffmpeg -v error -y -i "${a%%|*}" -vf "scale=2160:2600:force_original_aspect_ratio=increase,crop=2160:2600:(iw-2160)*${a##*|}:(ih-2600)/2,zoompan=z='min(zoom+0.0012,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=90:s=1080x1300:fps=30,pad=1080:1920:0:0:black" -pix_fmt yuv420p -c:v libx264 -crf 17 -preset veryfast "$t/$i.mp4"
  echo "file $t/$i.mp4" >> "$t/l.txt"; i=$((i+1))
done
ffmpeg -v error -y -f concat -safe 0 -i "$t/l.txt" -c copy "$out"
