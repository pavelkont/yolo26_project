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

└── labels/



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

│   ├── train/

│   ├── val/

│   └── test/

└── labels/

&#x20;   ├── train/

&#x20;   ├── val/

&#x20;   └── test/

```



\## Model Training



Train the model using the following command:



```bash

yolo detect train model=yolo26n.pt data=data.yaml epochs=100 imgsz=640 batch=4 workers=0 device=cpu name=yolo26\_exp

```



Training parameters:



\- `model=yolo26n.pt` – pretrained YOLO26n weights.

\- `data=data.yaml` – dataset configuration file.

\- `epochs=100` – number of training epochs.

\- `imgsz=640` – input image size.

\- `batch=4` – batch size.

\- `workers=0` – number of data loading workers.

\- `device=cpu` – training on CPU.



Training results are saved to:



```text

runs/detect/yolo26\_exp/

```



\## Inference



After training, the best model weights are stored in:



```text

runs/detect/yolo26\_exp/weights/best.pt

```



The trained model can be used for detection on images, video files and webcam streams.



\### Image inference



Detection on a single image:



```bash

yolo detect predict model=runs/detect/yolo26\_exp/weights/best.pt source=test\_media/photo.jpg conf=0.25 save=True

```



Detection on a set of images:



```bash

yolo detect predict model=runs/detect/yolo26\_exp/weights/best.pt source=test\_media/images conf=0.25 save=True

```



\### Video inference



Detection on a video file:



```bash

yolo detect predict model=runs/detect/yolo26\_exp/weights/best.pt source=test\_media/video.mp4 conf=0.25 save=True

```



\### Webcam inference



Real-time detection using a webcam:



```bash

yolo detect predict model=runs/detect/yolo26\_exp/weights/best.pt source=0 show=True

```



The inference results are saved in:



```text

runs/detect/

```



\## Results



Training results are stored in:



```text

runs/detect/yolo26\_exp/

```



The directory contains:



\- weights/best.pt – trained model weights.

\- results.png – training metrics visualization.

\- confusion\_matrix.png – confusion matrix for model evaluation.

\- results.csv – training metrics history.



Inference results are stored in:



```text

runs/detect/

```



The generated images and videos contain detected objects with bounding boxes and confidence scores.

