import cv2
import matplotlib.pyplot as plt
def display_image(image, title="image"):
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    plt.imshow(image_rgb)
    plt.title(title)
    plt.axis("off")
    plt.show()