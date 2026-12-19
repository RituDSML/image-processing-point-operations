Image Processing – Point Operations

A practical computer vision project exploring fundamental image point operations using Python, NumPy, and OpenCV.

Project Overview

This project implements image point operations to understand how individual pixel intensity values can be transformed to improve or modify image appearance.

The project uses a collection of sample images to explore different intensity transformations and their effects.

Implemented Operations

The following operations have been implemented using NumPy:

Image Negative

Brightness Adjustment

Contrast Adjustment

Contrast Adjustment Around Midpoint

Contrast Stretching

Piecewise Linear Contrast Stretching

Histogram Equalization

Log Transformation

Gamma Correction

Technologies Used

Python

NumPy

OpenCV

Matplotlib

Project Structure

image-processing-point-operations/
│
├── data/
│   ├── original/
│   └── processed/
│
├── src/
│   ├── inspect_images.py
│   ├── main.py
│   ├── point_operations.py
│   ├── save_images.py
│   └── visualization.py
│
├── .gitignore
└── requirements.txt

Running the Project

Clone the repository:

git clone https://github.com/RituDSML/image-processing-point-operations.git

Navigate to the project directory:

cd image-processing-point-operations

Install the dependencies:

pip install -r requirements.txt

Run the project:

python src/main.py

Processed images will be saved in data/processed/.

Project Goals

Understand fundamental image-processing concepts.

Develop practical experience with pixel intensity transformations.

Implement image-processing operations using NumPy.

Extend the implementations using OpenCV and compare the results.
