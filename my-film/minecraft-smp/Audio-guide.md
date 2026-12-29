# Offline sound review

Run from my-film in PowerShell. Substitute a recording path and use fresh output names. The examples cover the first 60 seconds. Use --start 60 --seconds 60 for the next minute or --stream 1 for the second audio track. Prefer separate game, mic and music tracks.

~~~powershell
python minecraft-smp/tools/sound_events.py "clip.mp4" --out "minecraft-smp/events.md"
python minecraft-smp/tools/match_sfx.py "clip.mp4" "public/sfx" --out "minecraft-smp/matches.md"
python minecraft-smp/tools/audio_review.py "clip.mp4" --speech --out "minecraft-smp/voice.md"
~~~

Use sound_events for broad sound categories, match_sfx for samples from the supplied library and audio_review for dialogue, levels and attacks. Labels and times are estimates. Review uncertain events against the picture. Never assume a predicted label proves something happened. The library check compares up to the first four seconds per file at original speed. Similar effects can overlap and the conservative 0.80 threshold can miss buried sounds.

Test results: birds.wav classified as Bird. lock.wav was mistaken for a beep but matched itself at 1.00 in the library check. Marching was mistaken for percussion. No cloud audio upload.

[ONNX weights](https://huggingface.co/mydubber-org/yamnet-onnx) and [class map](https://github.com/tensorflow/models/blob/master/research/audioset/yamnet/yamnet_class_map.csv). Model checksum matched the model card.

[[Scripted SMP editing lab]]
