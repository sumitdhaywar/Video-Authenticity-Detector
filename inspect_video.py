
import cv2

video = cv2.VideoCapture("data/sample_videos/sample.mp4")

if not video.isOpened():
    print("Unable to open video")

else:
    fps = video.get(cv2.CAP_PROP_FPS)
    width = video.get(cv2.CAP_PROP_FRAME_WIDTH)
    height = video.get(cv2.CAP_PROP_FRAME_HEIGHT)
    total_frames = video.get(cv2.CAP_PROP_FRAME_COUNT)

    duration = total_frames / fps

    print("VIDEO INFORMATION")
    print("-----------------")
    print("FPS:", fps)
    print("Width:", width)
    print("Height:", height)
    print("Total frames:", total_frames)
    print("Duration:", duration, "seconds")

video.release()
