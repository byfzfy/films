# usage: bash studio/editor/encode.sh <frames dir> <film>    Blender frames -> public/life/<film>.mp4 (right colours for Remotion)
export PATH="$PATH:/d/studio/tools/ffmpeg/bin"
ffmpeg -y -loglevel error -framerate 30 -i $1/f_%05d.jpg -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709" -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 15 -movflags +faststart public/life/$2.mp4 && ffprobe -v error -show_entries stream=nb_frames,duration -of csv=p=0 public/life/$2.mp4
