import bpy
import os
import glob

workdir = os.path.split(bpy.data.filepath)[0]
modelfiles = glob.glob (workdir+'\\*.fbx')
for model_f in modelfiles:
    bpy.ops.import_scene.fbx(filepath=model_f)
    modelname = os.path.split(model_f)[1].split(".")[0]
    blendpath = workdir+'\\'+modelname+'.blend'


# make texture paths relative for the new shaders
for image in bpy.data.images:
    oldpath = image.filepath
    tex_name = os.path.split(oldpath)[1]
    if tex_name == '':
        print('No image name here or already relative path '+oldpath)
    else:
        newpath = '//textures\\'+tex_name
        print(newpath)
        image.filepath = newpath
        image.reload()
bpy.ops.wm.save_as_mainfile(filepath=blendpath)