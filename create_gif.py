import imageio.v3 as iio
import os

filenames = []
for root, dirs, files in os.walk("Gif/Images"):
    filenames = files

images = []

for filename in filenames:
    images.append(iio.imread("Gif/Images/"+filename))

iio.imwrite('Gif/george.gif', images, duration = 50, loop = 0)