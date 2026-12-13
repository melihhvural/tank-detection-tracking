# Tank Detection & Tracking System (YOLOv8)

A real-time computer vision pipeline developed using **YOLOv8** to detect and track tanks/armored vehicles in video streams.

## 🛠️ Technologies & Tools
* **Language:** Python
* **Deep Learning & CV:** Ultralytics YOLOv8 (`yolov8s`), OpenCV
* **Dataset Management:** Roboflow (`data.yaml`)

## 📂 Repository Structure
* `train.py` — Trains the YOLOv8s model on the custom tank dataset.
* `predict.py` — Runs object detection inference on test images/videos.
* `track.py` — Performs continuous multi-frame target tracking.
* `tank_demo.avi` — Sample output video demonstrating real-time detection and tracking.

## 🚀 How to Run
1. Install dependencies:
   - `pip install ultralytics opencv-python`
2. Run tracking on a video source:
   - `python track.py`
