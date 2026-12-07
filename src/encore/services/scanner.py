import logging
from pathlib import Path

# Music Folders are strictly read-only

EXTLIST = [
    ".flac",
    ".mp3",
    ".m4a",
    ".ogg", 
    ".opus", 
    ".wav"
]

log = logging.getLogger(__name__)

def scanLibrary(lib_dirs: list[Path]) -> list[Path]:
    total_song_list: list[Path] = []

    log.info(msg= "Scanning Songs...")
    log.debug(msg= f"{len(lib_dirs)} dirs received, {lib_dirs}")
    
    roots = findRoots(lib_dirs)
    for folder in roots:
        log.debug(msg= f"Scanning {folder} folder")
        songs_list: list[Path] = []
        
        for song in folder.rglob("*"):
            if song.is_file() and song.suffix.lower() in EXTLIST:
                songs_list.append(song)
        
        
        log.debug(msg= f"{len(songs_list)} songs found in: \"{folder}\"")
        total_song_list.extend(songs_list)    
        log.debug(msg= f"{len(total_song_list)} songs found till now...")
    
    log.info(msg= f"{len(total_song_list)} songs found in {roots}")
    return total_song_list


def findRoots(lib_dirs: list[Path]) -> list[Path]:
    roots: list[Path] = []
    for folder in sorted((p.resolve() for p in lib_dirs), key=lambda p: len(p.parts)):
        parent = next((r for r in roots if folder.is_relative_to(r)), None)
        if parent:
            log.warning(msg=f"Skipping \"{folder}\", already covered by \"{parent}\"")
            continue
        roots.append(folder)
    return roots