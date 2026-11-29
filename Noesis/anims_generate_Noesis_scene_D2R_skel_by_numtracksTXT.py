import glob
import shutil
import os

track_num = glob.glob ('d:\\Download\\Reexport\\**\\*tracks.txt', recursive=True)
for track in track_num:
    trackpath = os.path.split(track)[0]
    num_of_tracks =  int(os.path.split(track)[1].replace(' tracks.txt',''))   
    print(trackpath)
    print(num_of_tracks)
    for i in range (0, num_of_tracks):
        if (i in range(0,10)):
            anim_name = "anim_00"
        elif (i in range(10,100)):
            anim_name = "anim_0"
        else:
            anim_name = "anim_"
        outputfile = open(trackpath+'\\'+anim_name+str(i)+'.noesis', 'w')
        outputfile.write('NOESIS_SCENE_FILE)\n')
        outputfile.write('version 1\n')
        outputfile.write('physicslib		""\n')
        outputfile.write('defaultAxis		"0"\n')
        outputfile.write('\n')
        outputfile.write('object\n')
        outputfile.write('{\n')
        outputfile.write('    	name			"'+anim_name+str(i)+'"\n')
        outputfile.write('    	model			"skel.model"\n')
        outputfile.write('    	loadOptions		"-animtrack '+str(i)+'"\n')
        outputfile.write('\n')
        outputfile.write('}\n')
    outputfile.close()
