import bpy
import os
import glob

workdir = os.path.dirname(bpy.data.filepath)
texpath = os.path.join(workdir, 'textures')
print(texpath)
texturefiles = glob.glob ((texpath+'\\**\\*_alb.png'), recursive=True)
for texfile in texturefiles:
    texfile = texfile.lower()
    texName = os.path.basename(texfile)
    print(texName)
    matname = texName.replace('_alb.png','')
    print(matname)
        #sets up a new material
    new_mat = bpy.data.materials.new(matname)
    new_mat.use_fake_user = True
    new_mat.use_nodes = True
    node_tree = new_mat.node_tree
    links = new_mat.node_tree.links
        #create albedo node
    albedo_node = node_tree.nodes.new('ShaderNodeTexImage')
    albedo_node.image = bpy.data.images.load(texfile)
    albedo_node.image.colorspace_settings.name = 'sRGB'
    #albedo_node.image.alpha_mode = 'NONE'
    albedo_node.location.x = -600
    albedo_node.location.y = 300
    bsdf_node = node_tree.nodes.get("Principled BSDF")
    bsdf_node.location.x = -50
    bsdf_node.location.y = 200
    output_node = node_tree.nodes.get('Material Output')
        #link from Albedo Alpha to BSDF Alpha input
    links.new(albedo_node.outputs[1], bsdf_node.inputs[4])
        #links.new(albedo_node.outputs[0], bsdf_node.inputs[1])
        
        #ORM shader is created even if there's no ORM texture
    ormName = texfile.replace('_alb','_orm')
    print(ormName)
    ORM_texture_node = node_tree.nodes.new('ShaderNodeTexImage')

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
    if os.path.isfile(ormName) == True:
        print(ormName)
        print('ORM map is present')
        ORM_texture_node.image = bpy.data.images.load(ormName)
        ORM_texture_node.image.alpha_mode = 'NONE'
        ORM_texture_node.image.colorspace_settings.name = 'Non-Color'
    else:
        print('ORM Map is missing')
    #Normal shader is created even if there's no Normal texture
    nrmName = texfile.replace('_alb','_nrm')
    print(nrmName)
    NRM_texture_node = node_tree.nodes.new('ShaderNodeTexImage')
    NMap_node = node_tree.nodes.new('ShaderNodeNormalMap')
            
    links.new(NRM_texture_node.outputs[0], NMap_node.inputs[1])
    links.new(NMap_node.outputs[0], bsdf_node.inputs[5])
    NRM_texture_node.location.x = -600
    NRM_texture_node.location.y = -300
    if os.path.isfile(nrmName) == True:
        print('Normal Map is present')
        NRM_texture_node.image = bpy.data.images.load(nrmName)
        NRM_texture_node.image.alpha_mode = 'NONE'
        NRM_texture_node.image.colorspace_settings.name = 'Non-Color'
    else:
        print('NRM Map is missing')
                
    #SSS shader won't be created if the SSS texture is not found
    sssName = texfile.replace('_alb','_sss')
    if os.path.isfile(sssName) == True:
        print('sssName')
        SSS_texture_node = node_tree.nodes.new('ShaderNodeTexImage')
        SSS_texture_node.image = bpy.data.images.load(sssName)
        SSS_texture_node.image.alpha_mode = 'NONE'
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
    else:
        print('SSS Map is missing')
'''
for image in bpy.data.images:
    oldpath = image.filepath
    tex_name = os.path.split(oldpath)[1]
    if tex_name == '':
        print('No image name here or already relative path '+oldpath)
    else:
        newdirpath = oldpath.replace(workdir,'')
        newpath = os.path.join(newdirpath, tex_name)
        newpath = newpath.replace('\\textures','//textures')
        print(newpath)
        image.filepath = newpath
        image.reload()
        '''