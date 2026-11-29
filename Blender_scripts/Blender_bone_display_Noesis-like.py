import bpy

# --- SETĂRI (le poți ajusta după preferințe) ---
SPHERE_SCALE = 0.03      # Dimensiunea sferelor (ex: 0.02 pentru mai mici, 0.05 pentru mai mari)
SPHERE_NAME = "Joint_Shape_Helper"

def apply_joint_display():
    # 1. Activează Relationship Lines în toate ferestrele 3D Viewport
    for area in bpy.context.screen.areas:
        if area.type == 'VIEW_3D':
            for space in area.spaces:
                if space.type == 'VIEW_3D':
                    space.overlay.show_relationship_lines = True

    # 2. Creează (sau refolosește) obiectul sferă pentru Custom Shape
    sphere_obj = bpy.data.objects.get(SPHERE_NAME)
    if not sphere_obj:
        # Asigură-te că suntem în Object Mode înainte de a crea mesh-ul
        if bpy.context.object and bpy.context.object.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
           
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1.0, location=(0, 0, 0))
        sphere_obj = bpy.context.active_object
        sphere_obj.name = SPHERE_NAME
       
        # Ascunde sfera din viewport și randare ca să nu încurce scena
        sphere_obj.hide_viewport = True
        sphere_obj.hide_render = True

    # 3. Aplică forma pe toate obiectele de tip ARMATURE din scenă
    armatures = [obj for obj in bpy.context.scene.objects if obj.type == 'ARMATURE']
   
    if not armatures:
        print("Nu a fost găsit niciun Armature în scenă.")
        return

    for arm in armatures:
        # Activează afișarea formelor custom pe armature
        arm.data.show_bone_custom_shapes = True
       
        # Aplică sfera pe fiecare os (în Pose Mode se stochează custom_shape)
        for pose_bone in arm.pose.bones:
            pose_bone.custom_shape = sphere_obj
            pose_bone.use_custom_shape_bone_size = False  # Echivalentul debifării "Scale to Bone Length"
            pose_bone.custom_shape_scale_xyz = (SPHERE_SCALE, SPHERE_SCALE, SPHERE_SCALE)

    print(f"Succes! S-a aplicat aspectul de tip Joint pe {len(armatures)} armature(s).")

apply_joint_display()