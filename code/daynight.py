from pathlib import Path
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

def classify(meanChroma, dark_fraction):
    CHROMA_THRESHOLD = 5.0
    DARK_FRACTION_THRESHOLD = 0.5

    if meanChroma < CHROMA_THRESHOLD or dark_fraction > DARK_FRACTION_THRESHOLD:
        return "NIGHT"
    else:
        return "DAY"

fig, ax = plt.subplots()
fig.subplots_adjust(bottom=0.18)
caption = fig.text(0.5, 0.1, "", ha = "center", va = "center", fontsize = 12, color = "red")
ax.set_title("Day or Night Classification")
ax.axis("off")
plt.show(block = False)

imagePath = input("Enter the path to the image dataset: ")
imageDataset = Path(imagePath)

if imageDataset.is_dir():
    for imageFile in imageDataset.iterdir():
        if imageFile.is_file() and imageFile.suffix.lower() in [".jpg", ".jpeg", ".png"]:
            image = np.asarray(Image.open(imageFile).convert("RGB"))
            image = image[: -25]
            channelR = image[:, :, 0]
            channelG = image[:, :, 1]
            channelB = image[:, :, 2]
            luminanceArray = 0.299 * channelR + 0.587 * channelG + 0.114 * channelB
            dark_fraction = (luminanceArray < 40).mean()
            luminance = luminanceArray.mean()
            chroma = image.max(axis = 2) - image.min(axis = 2)
            meanChroma = chroma.mean()

            result = classify(meanChroma, dark_fraction)

            ax.clear()
            ax.axis("off")
            ax.imshow(image)
            ax.set_title("Day or Night Classification")
            caption.set_text(result)
            plt.pause(0.001)
            plt.waitforbuttonpress()

            print(f"Image: {imageFile.name}, Luminance: {luminance:.2f}, Mean Chroma: {meanChroma:.2f}, Classification: {result}")

else:
    print("The provided path is not a directory.")