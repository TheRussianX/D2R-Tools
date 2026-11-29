#No support for hair or fur shader!!!
import bpy
import os
import glob

workdir = os.path.dirname(bpy.data.filepath)
texpath = os.path.join(workdir, 'textures')
texturefiles = glob.glob (os.path.join(texpath, '*.png'))

modelfiles = glob.glob (os.path.join(workdir, '*.fbx'))
if modelfiles[0] != 'NULL':
    scenename = os.path.splitext(os.path.basename(modelfiles[0]))[0]
else:
    scenename = 'default'
blendpath = os.path.join(workdir, scenename+'.blend')

for model_f in modelfiles:
    bpy.ops.import_scene.fbx(filepath=model_f)
    
    
for mat in bpy.data.materials:
    if not mat.use_nodes or not mat.node_tree:
        continue
    else:
        node_tree = bpy.data.materials[mat.name].node_tree
        links = bpy.data.materials[mat.name].node_tree.links
        nodes = bpy.data.materials[mat.name].node_tree.nodes
        albedo_node = mat.node_tree.nodes.get('Image Texture')
        bsdf_node = mat.node_tree.nodes.get('Principled BSDF')
        output_node = mat.node_tree.nodes.get('Material Output')
    
        for mat_node in nodes:
            if mat_node.type == 'TEX_IMAGE':
                if mat_node.image is not None:
            
                   tex_filepath = bpy.path.abspath(mat_node.image.filepath).lower()
                   tex_name = os.path.split(tex_filepath)[1]
                   if '_nrm' in tex_name:
                       truncated_nrm = tex_name.replace('_nrm.png','')
                       suspected_alb = truncated_nrm+'_alb.png'
                       suspected2 = truncated_nrm+'.png'
                       suspected_alb_path = os.path.join(texpath,suspected_alb)
                       suspected2_path = os.path.join(texpath,suspected2)
                       print(suspected_alb_path)
                       print(suspected2_path)

                       if (suspected_alb_path in texturefiles) or (suspected2_path in texturefiles):
                           alb_name = suspected_alb
                           abnormalTexNaming = False
                           print(str(abnormalTexNaming))
                       else:
                           abnormalTexNaming = True
                           print(str(abnormalTexNaming))

                   else:
                       if ('_alb.png' in tex_name):
                           alb_name = tex_name
                           abnormalTexNaming = False
                           print(str(abnormalTexNaming))
                       else:
                           abnormalTexNaming = True
                           print('Abnormal texture naming, creating empty shader')
           #     else:
            #        print('Material has no image linked')
             #       abnormalTexNaming = True
 
        if abnormalTexNaming == False:
            orm_name = alb_name.replace('_alb.png','_orm.png')
            sss_name = alb_name.replace('_alb.png','_sss.png')
            orm_path = os.path.join(texpath, orm_name)
            if os.path.isfile(orm_path) == False:
                print('ORM file missing')
                ORMPresent = False
            else:
                print(orm_path)
                ORMPresent = True
            sss_path = os.path.join(texpath, sss_name) 
            if os.path.isfile(sss_path) == False:
                print('SSS file missing')
                SSSPresent = False
            else:
                print(sss_path)
                SSSPresent = True
        else:
            ORMPresent = False
            SSSPresent = False
    
        #create ORM nodes even if there's no ORM texture
        ORM_texture_node = node_tree.nodes.new('ShaderNodeTexImage')
        #load image only if is present in \textures\ 
        if ORMPresent == True:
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
                
        #create SSS nodes only if SSS texture is present
        if SSSPresent == True:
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


bpy.ops.wm.save_as_mainfile(filepath=blendpath)
