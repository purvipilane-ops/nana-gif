import imageio.v3 as iio
filenames=['nana1.jpg','nana2.jpg']
images=[]
for filename in filenames:
    images.append(iio.imread(filename))#imread loads an image
iio.imwrite('nana.gif',images,duration=500,loop=5)
