import glob
import shutil
import os

skeletons = glob.glob ('d:\\Download\\D2R_dump\\**\\*.skeleton', recursive=True)
for skel in skeletons:
    skelpath = os.path.split(skel)[0]
    skel_destination = skelpath.replace('\\skeleton','')
    print(skel)
    print(skel_destination)
    shutil.copyfile(skel, skel_destination+'\\skel.model')
