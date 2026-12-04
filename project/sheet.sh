#!/bin/bash
# sheet.sh VIDEO OUT [step] : contact sheet every N frames + still-frame count
S=${3:-8}; ffprobe -v error -count_frames -show_entries stream=nb_read_frames,r_frame_rate -of csv=p=0 "$1"
ffmpeg -loglevel error -y -i "$1" -vf "select='not(mod(n\,$S))',scale=420:-1,tile=6x6" -frames:v 1 "$2"
ffmpeg -loglevel error -i "$1" -vf "scale=640:-1,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YMAX:file=-" -f null - | grep YMAX | awk -F= '{ if ($2<=2) c++ } END { print "still frames:", c+0 }'
