import cv2
import numpy as np

def image_negative(image):
    return cv2.bitwise_not(image)

def adjust_brightness(image, value=100):
    return cv2.convertScaleAbs(image, alpha=1, beta=value)

def adjust_contrast(image, alpha=1.5):
    return cv2.convertScaleAbs(image, alpha=alpha, beta=0)

def adjust_contrast_midpoint(image, alpha=1.5, midpoint = 127.5):
    beta= midpoint*(1-alpha)
    return cv2.convertScaleAbs(image,alpha=alpha, beta=beta)

def contrast_stretching(image):
    if image.min() == image.max():
        return image.copy()
    return cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX)

def piecewise_contrast_stretching(image,control_points):
    for r,s in control_points:
        if not (0<r<255 and 0<=s<=255):
            raise ValueError("Use 0<r<255 and 0<=s<=255")
    points = [(0, 0)] + sorted(control_points) + [(255, 255)]
    x = [r for r, s in points]
    y = [s for r, s in points]
    lut = np.interp(np.arange(256), x, y).astype(np.uint8)
    return cv2.LUT(image, lut)

def histogram_equalization(image):
    if image.ndim == 2:
        return cv2.equalizeHist(image)
    ycrcb = cv2.cvtColor(image, cv2.COLOR_BGR2YCrCb)
    ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])
    return cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)

def log_transform(image):
    c = 255 / np.log(256)
    float_image = image.astype(np.float32)
    log_image = cv2.log(float_image + 1)
    return cv2.convertScaleAbs(log_image, alpha=c)

def gamma_correction(image, gamma=1.5):
    normalized = image.astype(np.float32) / 255.0
    corrected = cv2.pow(normalized, gamma)
    return cv2.convertScaleAbs(corrected, alpha=255)

