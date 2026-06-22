# # import numpy as np
# # from PIL import image
# # import matplotlib.pyplot as plt

# # image_path = input("enter image path:")

# # try:
# #     img = image.open(image_path)
# #     img_array = np.array(img)
# #     while True:
# #         print("\n ===== image processing menu =====")
# #         print("1. show original image")
# #         print("2. convert to grayscale")
# #         print("3. flip horizontally")
# #         print("4. flip vertically")
# #         print("5. increase brightness")
# #         print("6. decrease brightness")
# #         print("7. rotate 90 degrees")
# #         print("9.crop image")
# #         print(".exit")

# #         choice = input("enter tyour choice (1-9):")

# #         if choice == "1":
# #             plt.imshow(img_array)
# #             plt.title(" original image")
# #             plt.axis("off")
# #             plt.show()

# #         elif choice == "2":
# #             gray = np.mean(img_array,axis =2)
# #             plt.imshow(gray, cmap="gray")
# #             plt.title("grayscale image")
# #             plt.axis("off")
# #             plt.show()

# #         elif choice == "3":
# #             flipped = img_array[:, ::-1]
# #             plt.imshow(flipped)
# #             plt.title("horizontal flip")
# #             plt.axis("off")
# #             plt.show()

# #         elif choice == "4":
# #             flipped = img_array[::-1,:]
# #             plt.imshow(flipped)
# #             plt.title("vertical flip")
# #             plt.axis("off")
# #             plt.show()

# #         elif choice == "5":
# #             bright = np.clip(img_array +50,0,255)
# #             plt.imshow(bright.astype(np.uint8))
# #             plt.title("brightness increased")
# #             plt.axis("off")
# #             plt.show()

# #         elif choice == "6":
# #             dark = np.clip(img_array -50 ,0,255)
# #             plt.imshow(dark.astype(np.unit8))
# #             plt.title("brightness decreased")
# #             plt.axis("off")
# #             plt.show()

# #         elif choice == "7":
# #             rotated = np.rot90(img_array)
# #             plt.imshow(rotated)
# #             plt.imshow("rotated 90 dgrees")
# #             plt.axis("off")
# #             plt.show()
        
# #         elif choice == "8":
# #             print("\n enter crop coordinates:")
# #             start_row = int(input("start row:"))
# #             end_row = int(input("end row:"))
# #             start_col = int(input("start coloumn:"))
# #             end_col = int(input(" end column:"))

# #             cropped = img_array[start_row:end_row,start_col:end_col]

# #             plt.imshow(cropped)
# #             plt.title("cropped image")
# #             plt.axis("off")
# #             plt.show()

# #         elif choice == "9":
# #             print(" thank you for using image processor!")
# #             break
        
# #         else:
# #             print("invalid choice . please try again.")

# # except FileNotFoundError:
# #     print("image file not found!")
# # except Exception as e:
# #     print("error:",e)


# import numpy as np
# from PIL import Image
# import matplotlib.pyplot as plt

# image_path = input("enter the image")

# try:
#     img = Image.open(image_path)
#     img_array = np.array(img)

#     while True:
#         print("\n ==== IMAGE PROCESSING MENU====")
#         print("1. show original Image")
#         print("2.convert to Grayscale")
#         print("3.Flip Horizontally")
#         print("4. Flip Vrtically ")
#         print("5. Increase Brightness")
#         print("6. Decrease Brightness")
#         print("7. Rotate 90 Degrees")
#         print("8. Crop Image")
#         print("9. Exit")

#         choice = input("enter your choice(1-9):")

#         if choice =="1":
#             plt.imshow(img_array)
#             plt.title(" Original Image")
#             plt.axis("off")
#             plt.show()

#         elif choice == "2":
#             gray = np.mean(img_array ,axis =2)
#             plt.imshow(gray, cmap = "gray")
#             plt.title (" Grayscale Image")
#             plt.axis("off")
#             plt.show()

#         elif choice == "3":
#             flipped = img_array[:,::-1]
#             plt.imshow(flipped)
#             plt.title("horizontal flip")
#             plt.axis("off")
#             plt.show()

#         elif choice == "5":
#             bright = np.clip(img_array +50,0,255)
#             plt.imshow(bright.astype(np.uint8))
#             plt.title("brightness increased")
#             plt.axis("off")
#             plt.show()

#         elif choice == "6":
#             dark = np.clip(img_array - 50,0,255)
#             plt.imshow(dark.astype(np.uint8))
#             plt.title("brightness decreased")
#             plt.axis("off")
#             plt.show()

#         elif choice == "7":
#             rotated = np.rot90(img_array)
#             plt.imshow(rotated)
#             plt.title(" rotate 90 degrees")
#             plt.axis("off")
#             plt.show()

#         elif choice == "8":
#             print("\n enter crop coordinates:")
#             start_row = int(input("start row:"))
#             end_row = int(input("end row:"))
#             start_col = int(input("start coloumn:"))
#             end_col = int(input("end coloumn:"))

#             cropped = img_array[start_row:end_row,start_col:end_col]
#             plt.imshow(cropped)
#             plt.title("cropped Image")
#             plt.axis("off")
#             plt.show()

#         elif choice == "9":
#             print("Thank you for using Image processor!")
#             break
#         else:
#             print("Invalid choice, please try again.")

# except FileNotFoundError:
#     print("Image fle not found!")
# except Exception as e:
#     print("Error:",e)

