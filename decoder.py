import cv2
import numpy as np
import json
def decode(video_name, use_delta=True):
    cap = cv2.VideoCapture(video_name)
    video = []


    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        screen = []
        print("Processing frame:", len(video))
        for y in range(gray.shape[0]):
            row = []
            for x in range(gray.shape[1]):
                
                value = gray[y, x]
                row.append(0 if value < 128 else 1)
            screen.append(row)

        video.append(screen)
    
    cap.release()
    video = np.array(video, dtype=np.uint8)

    

    selected_video = video[::2]
    video = None
    formatted_video = []
    last_frame = selected_video[0]
    for index, frame in enumerate(selected_video):
        print(index)
        if index == 0:
            if use_delta:
                formatted_frame = np.bitwise_xor(frame, np.zeros_like(frame))
            else:
                formatted_frame = frame
            formatted_video.append(formatted_frame)
            continue
        if use_delta:
            formatted_frame = np.bitwise_xor(frame, last_frame)
        else:
            formatted_frame = frame
        last_frame = frame
        formatted_video.append(formatted_frame)
    return np.array(formatted_video.copy())
if __name__ == "__main__":
    frames = decode("./badapple_but_fuzzy.mp4", use_delta=False)

    frames_split = np.array_split(frames, 32, axis=0)

    for i, split in enumerate(frames_split):
        print(f"Saving part {i} / {len(frames_split)}")
        json.dump(split.tolist(), open(f"./frames_part_{i}.json", "w"))
