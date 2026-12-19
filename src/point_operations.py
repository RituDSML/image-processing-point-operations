import numpy as np
def image_negative(image):
    negative=255-image
    return negative

def adjust_brightness(image, value):
    bright_image = image.astype(np.int16) + value
    bright_image = np.clip(bright_image, 0, 255)
    return bright_image.astype(np.uint8)

def adjust_contrast(image, alpha):
    contrast_image = image.astype(np.int32)*alpha
    contrast_image = np.clip(contrast_image, 0, 255)
    return contrast_image.astype(np.uint8)

def adjust_contrast_midpoint(image, alpha,midpoint=127.5):
    contrast_image = image.astype(np.float32)
    contrast_image = alpha* (contrast_image - midpoint) + midpoint
    contrast_image = np.clip(contrast_image, 0, 255)
    return contrast_image.astype(np.uint8)

def contrast_stretching(image):
    min_val= np.min(image)
    max_val= np.max(image)

    if max_val == min_val:
        return image.copy()

    stretched_image = (
        (image.astype(np.float32)-min_val)/(max_val-min_val)*255
    )
    return stretched_image.astype(np.uint8)

def piecewise_contrast_stretching(image, control_points):
    for r,s in control_points:
        if not (0<r<255 and 0<=s<=255):
            raise ValueError("use 0<r<255 and 0<=s<=255")

    points = [(0, 0)] + sorted(control_points) + [(255, 255)]
    x,y=zip(*points)
    return np.rint(np.interp(image,x,y)).astype(np.uint8)

def histogram_equalization(image):
    histogram = np.bincount(image.flatten(), minlength=256)
    total_pixels = image.size
    pdf = histogram/total_pixels
    cdf = np.cumsum(pdf)
    cdf_min = cdf[cdf>0].min()
    if cdf_min == 1:
        return image.copy()
    equalized_values = np.round(
        (cdf - cdf_min) / (1 - cdf_min) * 255
    ).astype(np.uint8)
    equalized_image = equalized_values[image]
    return equalized_image
def log_transform(image):
    image= image.astype(np.float32)
    image=image+1
    c = 255 / np.log(256)
    log= c * np.log(image)
    return log.astype(np.uint8)
def gamma_correction(image, gamma, c=1):
    image = image.astype(np.float32)
    image = image / 255
    image = c * (image ** gamma)
    image = image * 255
    image = np.clip(image, 0, 255)
    return np.rint(image).astype(np.uint8)

   

