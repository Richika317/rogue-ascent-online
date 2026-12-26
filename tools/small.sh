ffmpeg -y -loglevel error -i "$1" -vf scale=960:-2 -c:v libx264 -crf 30 -maxrate 2600k -bufsize 5M -preset fast -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$2"
