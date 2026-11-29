import os
import pathlib
import glob

# delete LOD 1 to 4, keep LOD 0
list_conv_skel = glob.glob ('d:\\Download\\Reexport\\**\\skel.fbx', recursive=True)
for file in list_conv_skel:
    print(file)
    os.remove(file)


