import os
import pathlib

# delete all fbx from target folder tree
root_dir = pathlib.Path('d:/Download/D2R_dump/_clean/')
for file in root_dir.rglob('*.*'):
    if str(file).endswith('.fbx'):
        print(file)
        os.remove(file)
