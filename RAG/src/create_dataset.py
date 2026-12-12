import pandas as pd
# import ollama

data = [
    {
        "record_id": "M001",
        "model_name": "ResNet50",
        "task": "Image Classification",
        "dataset": "ImageNet",
        "accuracy": 76.1,
        "f1_score": 0.758,
        "parameters_m": 25.6,
        "inference_ms": 12.5,
        "year": 2016,
        "architecture": "CNN",
        "description": "A deep residual convolutional neural network using skip connections."
    },
    {
        "record_id": "M002",
        "model_name": "EfficientNet-B0",
        "task": "Image Classification",
        "dataset": "ImageNet",
        "accuracy": 77.1,
        "f1_score": 0.769,
        "parameters_m": 5.3,
        "inference_ms": 8.2,
        "year": 2019,
        "architecture": "CNN",
        "description": "A lightweight CNN using compound scaling to balance model depth, width and resolution."
    },
    {
        "record_id": "M003",
        "model_name": "MobileNetV3",
        "task": "Image Classification",
        "dataset": "ImageNet",
        "accuracy": 75.2,
        "f1_score": 0.749,
        "parameters_m": 5.4,
        "inference_ms": 5.1,
        "year": 2019,
        "architecture": "CNN",
        "description": "An efficient mobile architecture designed for low computational cost."
    },
    {
        "record_id": "M004",
        "model_name": "ViT-B/16",
        "task": "Image Classification",
        "dataset": "ImageNet",
        "accuracy": 81.8,
        "f1_score": 0.816,
        "parameters_m": 86.6,
        "inference_ms": 18.4,
        "year": 2020,
        "architecture": "Vision Transformer",
        "description": "A transformer-based vision model that processes images as sequences of patches."
    },
    {
        "record_id": "M005",
        "model_name": "DenseNet121",
        "task": "Image Classification",
        "dataset": "ImageNet",
        "accuracy": 74.9,
        "f1_score": 0.747,
        "parameters_m": 8.0,
        "inference_ms": 10.2,
        "year": 2017,
        "architecture": "CNN",
        "description": "A densely connected convolutional network that reuses features across layers."
    },
    {
        "record_id": "M006",
        "model_name": "ResNet18",
        "task": "Image Classification",
        "dataset": "CIFAR-10",
        "accuracy": 94.2,
        "f1_score": 0.941,
        "parameters_m": 11.7,
        "inference_ms": 3.8,
        "year": 2016,
        "architecture": "CNN",
        "description": "A compact residual network suitable for image classification."
    },
    {
        "record_id": "M007",
        "model_name": "UNet",
        "task": "Image Segmentation",
        "dataset": "DRIVE",
        "accuracy": 95.0,
        "f1_score": 0.824,
        "parameters_m": 31.0,
        "inference_ms": 15.0,
        "year": 2015,
        "architecture": "CNN",
        "description": "An encoder-decoder architecture with skip connections for biomedical image segmentation."
    },
    {
        "record_id": "M008",
        "model_name": "DeepLabV3",
        "task": "Image Segmentation",
        "dataset": "Cityscapes",
        "accuracy": 92.1,
        "f1_score": 0.811,
        "parameters_m": 42.0,
        "inference_ms": 22.0,
        "year": 2017,
        "architecture": "CNN",
        "description": "A semantic segmentation architecture using atrous convolution and spatial pyramid pooling."
    },
    {
        "record_id": "M009",
        "model_name": "Faster R-CNN",
        "task": "Object Detection",
        "dataset": "COCO",
        "accuracy": 40.2,
        "f1_score": 0.390,
        "parameters_m": 41.0,
        "inference_ms": 45.0,
        "year": 2015,
        "architecture": "CNN",
        "description": "A two-stage object detection model using a region proposal network."
    },
    {
        "record_id": "M010",
        "model_name": "YOLOv8",
        "task": "Object Detection",
        "dataset": "COCO",
        "accuracy": 37.3,
        "f1_score": 0.365,
        "parameters_m": 11.2,
        "inference_ms": 8.0,
        "year": 2023,
        "architecture": "CNN",
        "description": "A real-time object detection architecture designed for efficient inference."
    }
]

df = pd.DataFrame(data)

# Mark all initial records as illustrative
df["source"] = "synthetic_demo"
df["is_synthetic"] = True

df.to_csv(
    "data/raw/ml_benchmarks.csv",
    index=False
)

print("Dataset created successfully!")
print("Shape:", df.shape)
print(df.head())