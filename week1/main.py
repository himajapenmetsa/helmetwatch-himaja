import cv2
from pathlib import Path


folder = Path(__file__).resolve().parent

input_path = folder / "input.mp4"
output_path = folder / "output.mp4"


cap = cv2.VideoCapture(str(input_path))

if not cap.isOpened():
    print("Error: Could not open input video.")
    exit()


fps = cap.get(cv2.CAP_PROP_FPS)
wid = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
ht = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

if fps <= 0:
    print("Error: Invalid video FPS.")
    cap.release()
    exit()

fourcc = cv2.VideoWriter_fourcc(*'mp4v')

out = cv2.VideoWriter(
    str(output_path),
    fourcc,
    fps,
    (wid, ht)
)

if not out.isOpened():
    print("Error: Could not create output video.")
    cap.release()
    exit()

frame_number = 0

while True:

    
    ret, frame = cap.read()

    if not ret:
        break

    frame_number += 1

    
    time_in_seconds = (frame_number - 1) / fps

    minutes = int(time_in_seconds // 60)
    seconds = time_in_seconds % 60

    timestamp = f"{minutes:02d}:{seconds:06.3f}"

    
    cv2.rectangle(
        frame,
        (50, 50),
        (300, 200),
        (0, 255, 0),
        2
    )

    
    cv2.putText(
        frame,
        f"Frame: {frame_number}",
        (50, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    
    cv2.putText(
        frame,
        f"Time: {timestamp}",
        (50, 230),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    
    out.write(frame)

cap.release()
out.release()

print("Video processing completed!")
print("Output saved at:", output_path)