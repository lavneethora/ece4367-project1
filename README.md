# ECE 4367 Project 1: Day or Night Classifier

Classifies trail camera photographs as taken by day or by night.

## The idea

The cameras switch to infrared after dark, so night frames come back grayscale
while day frames are in colour. That makes mean chroma, the average spread
between the brightest and the darkest colour channel in each pixel, a clean
separator: near zero for an infrared frame, well above zero for a daylight one.
A dark fraction test sits alongside it to catch a frame that is in colour but
almost entirely unlit.

Every frame carries a 25 row information bar along the bottom. It is cropped
before any statistic is computed, because its white text would otherwise skew
both the brightness and the chroma.

## Running it

    python code/daynight.py

It asks for the path to a directory of images, then steps through them one at a
time. Press a key in the figure window to advance. Each frame prints its
luminance, mean chroma and classification.

The image set is course material and is not included here.

Requires numpy, pillow and matplotlib.
