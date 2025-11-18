ffmpeg -i red-1920x1080.mp4 \
-vf "\
    drawtext=text='Timer\: %{pts}':fontsize=160:fontcolor=black:x=300:y=400:box=1:boxcolor=black@0.3,\
" \
-c:a copy -c:v libx265 -crf 18 -preset slow -pix_fmt yuv420p red-1920x1080-timer-h265.mp4