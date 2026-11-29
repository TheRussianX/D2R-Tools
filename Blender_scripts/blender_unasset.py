import bpy

# Contor pentru a vedea câte materiale au fost modificate
count = 0

# Trecem prin toate materialele salvate în fișierul curent
for material in bpy.data.materials:
    # Verificăm dacă materialul este definit ca asset
    if material.asset_data is not None:
        material.asset_clear()
        count += 1

print(f"Operațiune finalizată! {count} materiale nu mai sunt marcate ca assets.")
