import os
import json
import numpy as np
from stl import mesh

def make_frame(frame):
    cubes = []
    cube_verts = np.array([
        [0,0,0],
        [1,0,0],
        [1,1,0],
        [0,1,0],
        [0,0,1],
        [1,0,1],
        [1,1,1],
        [0,1,1]
    ])
    faces_idx = np.array([
        [0,3,1],[1,3,2],
        [4,5,7],[5,6,7],
        [0,1,4],[1,5,4],
        [1,2,5],[2,6,5],
        [2,3,6],[3,7,6],
        [3,0,7],[0,4,7],
    ])

    for y, row in enumerate(frame):
        for x, cell in enumerate(row):
            if cell == 1:
                v = cube_verts + np.array([x, -y, 0])
                for f in faces_idx:
                    cubes.append(v[f])

    if cubes:
        cubes = np.array(cubes)
        frame_mesh = mesh.Mesh(np.zeros(cubes.shape[0], dtype=mesh.Mesh.dtype))
        for i, f in enumerate(cubes):
            frame_mesh.vectors[i] = f
    else:
        # create an empty mesh to save
        frame_mesh = mesh.Mesh(np.zeros(0, dtype=mesh.Mesh.dtype))

    return frame_mesh


import time
import gc








file_index = 32
frames = json.load(open(f"./frame_files/frames_part_{file_index}.json", "r"))
print(f"./frame_files/frames_part_{file_index}.json")

for index, frame in enumerate(frames):
    start_time = time.time()
    frame_mesh = make_frame(frames[index])
    frame_made_in = time.time() - start_time

    save_path = f"./frames/frame_{index + file_index * len(frames)}.stl"
    frame_mesh.save(save_path)

    print(f"Saved: {save_path}, time taken: {time.time() - start_time:.2f} seconds, frame made in: {frame_made_in:.2f} seconds")

    del frame_mesh
    gc.collect()



exit()
for file_index, file in enumerate(os.listdir("./frame_files")):
    frames = json.load(open(f"./frame_files/frames_part_{file_index}.json", "r"))
    print(f"./frame_files/frames_part_{file_index}.json")

    for index, frame in enumerate(frames):
        start_time = time.time()
        frame_mesh = make_frame(frames[index])
        frame_made_in = time.time() - start_time

        save_path = f"./frames/frame_{index + file_index * len(frames)}.stl"
        frame_mesh.save(save_path)

        print(f"Saved: {save_path}, time taken: {time.time() - start_time:.2f} seconds, frame made in: {frame_made_in:.2f} seconds")

        del frame_mesh
        gc.collect()
