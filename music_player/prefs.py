# Music Player Settings

from pathlib import Path

media_file_extensions = '.flac .mp3 .ogg .oga .wav .m4a .m4b'.lower().split()
ignore_files = '*.jpg *.JPG *.jpeg *.nfo *.png README'
for ext in media_file_extensions:
    assert ext[0] == '.'
restart_path = Path('.mp-restart').expanduser()
now_playing_path = Path('~/.nowplaying').expanduser()
separator = '### skip the following songs ###'
skip_song_that_was_playing_when_last_killed = True
show_album = True
show_track = False
now_playing_sep = '—'
summary_sep = '—'
title_color = 'magenta'
artist_color = 'blue'
album_color = 'cyan'
path_color = 'yellow'
punct_color = 'green'
