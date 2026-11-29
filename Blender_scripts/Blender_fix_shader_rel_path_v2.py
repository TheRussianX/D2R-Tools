#No support for hair or fur shader!!!
import bpy
import os
import glob

workdir = os.path.dirname(bpy.data.filepath)
texpath = os.path.join(workdir, 'textures')
texturefiles = glob.glob (os.path.join(texpath, '*_alb.png'))
    
for mat in bpy.data.materials:
    node_tree = bpy.data.materials[mat.name].node_tree
    links = bpy.data.materials[mat.name].node_tree.links
    nodes = bpy.data.materials[mat.name].node_tree.nodes
    albedo_node = mat.node_tree.nodes.get('Image Texture')
    bsdf_node = mat.node_tree.nodes.get('Principled BSDF')
    output_node = mat.node_tree.nodes.get('Material Output')
    
    for mat_node in nodes:
        if mat_node.type == 'TEX_IMAGE' :
            tex_filepath = bpy.path.abspath(mat_node.image.filepath)
            tex_name = os.path.split(tex_filepath)[1]
            if '_alb.png' in tex_name:
                alb_name = tex_name
    if alb_name != '':
        orm_name = tex_name.replace('_alb.png','_orm.png')
        sss_name = tex_name.replace('_alb.png','_sss.png')
        orm_path = os.path.join(texpath, orm_name)
        if os.path.isfile(orm_path) == False:
            print('ORM file missing')
        else:
            print(orm_path)
            #create nodes
            ORM_texture_node = node_tree.nodes.new('ShaderNodeTexImage')
            ORM_texture_node.image = bpy.data.images.load(orm_path)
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
            bsdf_node.location.x = -50
            bsdf_node.location.y = 200
            ORM_texture_node.location.x = -600
            ORM_texture_node.location.y = 0
            SeparateColor_node.location.x = -300
            SeparateColor_node.location.y = 100
            ColorMultiply_node.location.x = -240
            ColorMultiply_node.location.y = 448
                
        sss_path = os.path.join(texpath, sss_name) 
        if os.path.isfile(sss_path) == False:
            print('SSS file missing')
        else:
            #create nodes
            SSS_texture_node = node_tree.nodes.new('ShaderNodeTexImage')
            SSS_texture_node.image = bpy.data.images.load(sss_path)
            SSS_texture_node.image.colorspace_settings.name = 'Non-Color'
            SSS_texture_node.location.x = -900
            SSS_texture_node.location.y = -200
            links.new(SSS_texture_node.outputs[0], bsdf_node.inputs[8])
            #global IOR for skin
            bsdf_node.inputs[3].default_value = 1.2
            #Subsurface weight
            bsdf_node.inputs[8].default_value = 1
            #Subsurface scatter distance in meters
            bsdf_node.inputs[10].default_value = 0.01
            bsdf_node.subsurface_method = "RANDOM_WALK_SKIN"
            
# make texture paths relative for the new shaders and new imported materials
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
