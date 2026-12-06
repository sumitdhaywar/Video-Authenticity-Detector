import cv2
import numpy as np

width = 640
height = 480
fps = 30

video = cv2.VideoWriter(
    "data/sample_videos/sample.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (width, height)
)

for i in range(150):
    frame = np.zeros((height, width, 3), dtype=np.uint8)

    x = 50 + (i * 3)
    y = 240

    cv2.circle(frame, (x, y), 30, (0, 255, 0), -1)

    video.write(frame)

video.release()

print("Sample video created successfully!")