#-*- coding: utf-8 -*-
# Created on Tue Sep 5 13:34:06 2023
# @author: Luis Fernando Monjaraz Briseno

import cv2 as cv
import numpy as np
import os

# Image file path
image_path = 'MH_YianGaruga.jpg'

# Verify file exists
if not os.path.exists(image_path):
    print(f'Error: Image file "{image_path}" not found')
    exit()

# Load images
img_original = cv.imread(image_path)
img_gray = cv.imread(image_path, cv.IMREAD_GRAYSCALE)

if img_original is None or img_gray is None:
    print(f'Error: Failed to load image "{image_path}"')
    exit()

rows, cols = img_gray.shape
sobel_result = np.zeros(img_gray.shape, dtype='float32')

# Sobel kernel masks for gradient detection
kernel_x = np.array([[-1, 0, 1], 
                     [-2, 0, 2], 
                     [-1, 0, 1]], dtype='float32')

kernel_y = np.array([[1, 2, 1], 
                     [0, 0, 0], 
                     [-1, -2, -1]], dtype='float32')

# Apply Sobel kernels to each pixel
for row in range(1, rows - 1):
    for col in range(1, cols - 1):
        # Extract 3x3 region around current pixel
        region = img_gray[row - 1:row + 2, col - 1:col + 2].astype('float32')
        
        # Calculate gradients in X and Y directions
        gradient_x = np.sum(region * kernel_x)
        gradient_y = np.sum(region * kernel_y)
        
        # Calculate gradient magnitude
        sobel_result[row, col] = np.sqrt(gradient_x**2 + gradient_y**2)

# Normalize the result to 0-255 range
min_val = np.min(sobel_result)
max_val = np.max(sobel_result)

if max_val - min_val > 0:
    sobel_result = 255 * (sobel_result - min_val) / (max_val - min_val)
else:
    sobel_result = np.zeros_like(sobel_result)

# Clip values and convert to uint8
sobel_result = np.clip(sobel_result, 0, 255).astype('uint8')

# Display results
cv.imshow('Original Image', img_original)
cv.imshow('Grayscale Image', img_gray)
cv.imshow('Sobel Edge Detection', sobel_result)
cv.waitKey(0)
cv.destroyAllWindows()