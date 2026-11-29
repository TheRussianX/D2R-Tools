import os
import pathlib

# delete LOD 1 to 4, keep LOD 0
root_dir = pathlib.Path('d:/Games/D2R/Work/data/data/hd/')
for file in root_dir.rglob('*.model'):
    if str(file).endswith(('_lod1.model', '_lod2.model', '_lod3.model', '_lod4.model')):
        print(file)
        os.remove(file)
