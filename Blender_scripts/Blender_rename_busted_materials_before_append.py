import bpy
from bpy import context as C

materials = bpy.data.materials
for material in materials:
    material.name = material.name+'.001'