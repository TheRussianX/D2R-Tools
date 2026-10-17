import bpy
import os
import glob

workdir = os.path.split(bpy.data.filepath)[0]
modelfiles = glob.glob (workdir+'\\*.fbx')
for model_f in modelfiles:
    bpy.ops.import_scene.fbx(filepath=model_f)
    modelname = os.path.split(model_f)[1].split(".")[0]
    #fbxpath = workdir+'\\'+modelname+'.fbx'
    blendpath = workdir+'\\'+modelname+'.blend'
    texpath = workdir+'\\textures\\'
    texturefiles = glob.glob (texpath+'*.png')
    for texfile in texturefiles:
        texName = os.path.split(texfile)[1]
      #  print(texName)
        if "_alb.png" in texName:
            matname = texName.replace('_alb.png','')
            #sets up a new material
            new_mat = bpy.data.materials.new(matname)
            new_mat.use_nodes = True
            node_tree = new_mat.node_tree
            links = new_mat.node_tree.links
            #create albedo node
            albedo_node = node_tree.nodes.new('ShaderNodeTexImage')
            albedo_node.image = bpy.data.images.load(texfile)
            albedo_node.image.colorspace_settings.name = 'sRGB'
            albedo_node.location.x = -600
            albedo_node.location.y = 300
            bsdf_node = node_tree.nodes.get("Principled BSDF")
            bsdf_node.location.x = -50
            bsdf_node.location.y = 200
            output_node = node_tree.nodes.get('Material Output')
            #link from Albedo Alpha to BSDF Alpha input
            links.new(albedo_node.outputs[1], bsdf_node.inputs[4])
            #links.new(albedo_node.outputs[1], bsdf_node.inputs[2])
            ormName = texfile.replace('_alb.png','_orm.png')
            #print(ormName)
            if os.path.isfile(ormName) == True:
                print('ORM map is present')
                ORM_texture_node = node_tree.nodes.new('ShaderNodeTexImage')
                ORM_texture_node.image = bpy.data.images.load(ormName)
                ORM_texture_node.image.colorspace_settings.name = 'Non-Color'
                SeparateColor_node = node_tree.nodes.new('ShaderNodeSeparateColor')
                ColorMultiply_node = node_tree.nodes.new('ShaderNodeMixRGB')
                #create links
                links.new(ORM_texture_node.outputs[0], SeparateColor_node.inputs[0])
                links.new(SeparateColor_node.outputs[0], ColorMultiply_node.inputs[2])
                links.new(SeparateColor_node.outputs[1], bsdf_node.inputs[2])
                links.new(SeparateColor_node.outputs[2], bsdf_node.inputs[1])
                links.new(ColorMultiply_node.outputs[0], bsdf_node.inputs[0])
                links.new(albedo_node.outputs[0], ColorMultiply_node.inputs[1])
                #golbal IOR
                bsdf_node.inputs[3].default_value = 1.2
                ColorMultiply_node.blend_type = "MULTIPLY"
                #tweak nodes positions
                ORM_texture_node.location.x = -600
                ORM_texture_node.location.y = 0
                SeparateColor_node.location.x = -300
                SeparateColor_node.location.y = 100
                ColorMultiply_node.location.x = -240
                ColorMultiply_node.location.y = 448
            nrmName = texfile.replace('_alb.png','_nrm.png')
            #print(nrmName)
            if os.path.isfile(nrmName) == True:
                print('Normal Map is present')
                NRM_texture_node = node_tree.nodes.new('ShaderNodeTexImage')
                NMap_node = node_tree.nodes.new('ShaderNodeNormalMap')
                NRM_texture_node.image = bpy.data.images.load(nrmName)
                NRM_texture_node.image.colorspace_settings.name = 'Non-Color'
                links.new(NRM_texture_node.outputs[0], NMap_node.inputs[1])
                links.new(NMap_node.outputs[0], bsdf_node.inputs[5])
                NRM_texture_node.location.x = -600
                NRM_texture_node.location.y = -300
            sssName = texfile.replace('_alb.png','_sss.png')
            if os.path.isfile(sssName) == True:
                print('SSS Map is present')
                SSS_texture_node = node_tree.nodes.new('ShaderNodeTexImage')
                SSS_texture_node.image = bpy.data.images.load(sssName)
                SSS_texture_node.image.colorspace_settings.name = 'Non-Color'
                SSS_texture_node.location.x = -900
                SSS_texture_node.location.y = -200
                links.new(SSS_texture_node.outputs[0], bsdf_node.inputs[9])
                #global IOR for skin
                bsdf_node.inputs[3].default_value = 1.2
                #Subsurface weight
                bsdf_node.inputs[8].default_value = 1
                #Subsurface scatter distance in meters
                bsdf_node.inputs[10].default_value = 0.01
                bsdf_node.subsurface_method = "RANDOM_WALK_SKIN"

        
    #print(modelname)
    print(fbxpath)
    print(blendpath)
    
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


#bpy.ops.wm.save_as_mainfile(filepath=blendpath)
