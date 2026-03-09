import FreeCAD
import FreeCADGui
import Mesh
from pivy import coin
import time

def load_stl(file_path, doc):

    
    Mesh.insert(file_path, doc.Name)


    mesh_obj = None
    for obj in doc.Objects:
        if hasattr(obj, "Mesh"):
            mesh_obj = obj
            break
    if mesh_obj is None:
        raise RuntimeError("No mesh object found")

    view = FreeCADGui.ActiveDocument.ActiveView
    view.viewTop()
    view.setCameraType("Orthographic")
    cam = view.getCameraNode()
    cam.position.setValue(321, -239, 600)
    cam.pointAt(coin.SbVec3f(321, -239, 0.5), coin.SbVec3f(0, 1, 0))    
    cam.height.setValue(600)
    FreeCADGui.updateGui()
    




    
import time, os, gc
from PIL import ImageGrab
offset = 2376
doc = FreeCAD.newDocument("frame")
for file_index, file in enumerate(os.listdir(r"C:\Users\epicg\OneDrive\Desktop\python\badapple\freecad\thing")):
    load_stl(rf"C:\Users\epicg\OneDrive\Desktop\python\badapple\freecad\thing\frame_{file_index+offset}.stl", doc)
    print(f"Loaded: frame_{file_index+offset}.stl")
    time.sleep(1)
    ImageGrab.grab().save(rf"C:\Users\epicg\OneDrive\Desktop\python\badapple\freecad\frames\frame_{file_index+offset}.png")
    time.sleep(1)
    doc.removeObject(doc.Objects[0].Name)
    gc.collect()
FreeCAD.closeDocument(doc.Name)