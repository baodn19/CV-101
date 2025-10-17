import matplotlib.pyplot as plt

# Define parameters
X1 = -5
X2 = 5
f = 1
length = []

for Z in range(10, 1000):
    x1 = -X1 * f / Z
    x2 = -X2 * f / Z
    length.append(abs(x2 - x1))

# Plot the results
plt.plot(length)
plt.xlabel('Z (Distance from aperture to the image plane)')
plt.ylabel('Length of the image')
plt.title('Image Length vs Distance from Aperture to Image Plane')
plt.show()