\# YOLO26 Object Detection



Object detection project based on the YOLO26 model.



The project demonstrates training, evaluation and inference of a custom object detection model for recognizing vehicles in images and video streams.



\## Features



\- Training a YOLO26 object detection model for vehicle detection.

\- Detection of vehicles in images.

\- Object detection on video files.

\- Real-time object detection using a webcam stream.

\- Model evaluation using precision, recall, mAP metrics and confusion matrix analysis.



\## Technologies



\- Python

\- Ultralytics YOLO

\- PyTorch

\- OpenCV

\- NumPy

\- Matplotlib



\## Dataset



The model was trained on the Car Detection dataset from Roboflow Universe.



Dataset source:

https://universe.roboflow.com/test-zoink/car-detection-l7zso/dataset/3/download/yolov8



The dataset contains annotated vehicle images exported from Roboflow in YOLO format and is compatible with Ultralytics YOLO training.



Classes used for training:

\- car

\- bus

\- truck



The dataset itself is not included in this repository. To reproduce the training process, download the dataset from the provided link, create the dataset/ directory in the project root, and extract the images and label files into the following structure:



dataset/

├── images/

└── labels/.



\## Installation



Clone the repository:



```bash

git clone https://gitflic.ru/project/pavelkont/yolo26\_project.git

cd yolo26\_project

```



Create and activate a virtual environment:



```bash

python -m venv .venv

```



Windows:



```bash

.venv\\Scripts\\activate

```



Install dependencies:



```bash

pip install ultralytics opencv-python numpy matplotlib

```



\## Dataset preparation



Run the dataset splitting script:



```bash

python split\_dataset.py

```



The script automatically splits the dataset into training, validation and test subsets (70% / 20% / 10%) and creates the required directory structure:



```text

dataset/

├── images/

│ ├── train/

│ ├── val/

│ └── test/

└── labels/

├── train/

├── val/

└── test/

```

