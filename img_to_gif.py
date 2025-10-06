import imageio

images = []
for cnt in range(1,177,1):
    name = "image"+str(cnt)+".PNG"
    images.append(imageio.imread(name))
    
imageio.mimsave('movie.gif', images, duration=0.06)