import os
from inspect_images import load_images
from visualization import display_image
from save_images import save_image
from point_operations import (
    image_negative,
    adjust_brightness,
    adjust_contrast,
    adjust_contrast_midpoint,
    contrast_stretching,
    piecewise_contrast_stretching,
    histogram_equalization,
    log_transform,
    gamma_correction
)


def main():

    images = load_images()
    value = 100
    alpha = 1.5
    control_points = [(60, 40), (160, 200)]
    gamma =2

    for filename, image in images.items():
        name, ext = os.path.splitext(filename)

        negative_image = image_negative(image)
        bright_image = adjust_brightness(image, value)
        contrast_image = adjust_contrast(image, alpha)
        contrast_midpoint_image = adjust_contrast_midpoint(image, alpha, midpoint=127.5)
        contrast_stretching_image = contrast_stretching(image)
        piecewise_contrast_stretching_image = piecewise_contrast_stretching(image, control_points)
        histogram_equalization_image = histogram_equalization(image)
        log_transformation_image = log_transform(image)
        gamma_correction_image = gamma_correction(image,gamma)



        display_image(image, title=name)
        display_image(negative_image, title=f"{name} Negative")
        display_image(bright_image, title=f"{name} Bright")
        display_image(contrast_image, title=f"{name} Contrast")
        display_image(contrast_midpoint_image, title=f"{name} Contrast-Midpoint")
        display_image(contrast_stretching_image, title=f"{name} with Contrast Stretching")
        display_image(piecewise_contrast_stretching_image, title=f"{name} Piecewise Contrast Stretching")
        display_image(histogram_equalization_image, title=f"{name} Histogram Equalization")
        display_image(log_transformation_image, title= f"{name} Log Transformation")
        display_image(gamma_correction_image, title= f"{name} Gamma Correction")

        negative_filename = f"{name}_negative{ext}"
        bright_filename = f"{name}_bright{ext}"
        contrast_filename = f"{name}_contrast{ext}"
        contrast_midpoint_filename = f"{name}_contrast_midpoint{ext}"
        contrast_stretched_filename = f"{name}_contrast_stretching{ext}"
        piecewise_contrast_stretched_filename = f"{name}_piecewise_contrast_stretching{ext}"
        histogram_equalized_filename = f"{name}_histogram_equalization{ext}"
        log_transformed_filename = f"{name}_log_transformed{ext}"
        gamma_corrected_filename = f"{name}_gamma_corrected{ext}"

        save_image(negative_image, negative_filename)
        save_image(bright_image, bright_filename)
        save_image(contrast_image, contrast_filename)
        save_image(contrast_midpoint_image, contrast_midpoint_filename)
        save_image(contrast_stretching_image, contrast_stretched_filename)
        save_image(piecewise_contrast_stretching_image, piecewise_contrast_stretched_filename)
        save_image(histogram_equalization_image, histogram_equalized_filename)
        save_image(log_transformation_image, log_transformed_filename)
        save_image(gamma_correction_image, gamma_corrected_filename)
    


if __name__ == "__main__":
    main()