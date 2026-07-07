from ultralytics import YOLO

model = YOLO("runs/detect/yolo26_exp/weights/best.pt")
metrics = model.val(data="data.yaml")

print(metrics.confusion_matrix.matrix)

cm = metrics.confusion_matrix.matrix
print("column sums:", cm.sum(axis=0))
print("row sums:", cm.sum(axis=1))