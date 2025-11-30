import numpy as np
from PIL import Image
import matplotlib.pyplot as plt


# array1  = np.array([[1,2,3],[4,5,6]])
# array2 = np.random.rand(3,3)
# array3 = np.zeros((4,4))

# np.save("array1.npy",array1)
# np.save("array2.npy",array2)
# np.save("array3.npy",array3)


# load_array1 = np.load("array1.npy")
# print(load_array1)
# load_array2 = np.load("array2.npy")
# print(load_array2)
# load_array3 = np.load("array3.npy")
# print(load_array2)


# try:

#     # Load the image
#     img = Image.open('ironthrone.jpg')  # Replace 'your_image.png' with your image file

#     # Convert the image to a NumPy array
#     img_array = np.asarray(img)

#     print(f"Image array shape: {img_array.shape}")
#     print(f"Image array data type: {img_array.dtype}")
#     np.save("Iron_Throne.npy",img_array)
    
# except FileNotFoundError:
#     print("Image not found")




try:
    load_img = np.load("Iron_Throne.npy")
    # print(load_img)

    #Display

    plt.figure(figsize=(10,5))
    plt.subplot(121)
    plt.imshow(load_img)
    plt.title("Iron Throne")
    plt.grid(False)
    plt.show()

except FileNotFoundError:
    print("File not found")

    