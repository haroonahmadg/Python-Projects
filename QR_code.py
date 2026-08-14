import qrcode as qr
import os

# Data to store in the QR code
name = input("Enter Your Name:")
num = int(input("Enter your number:"))
data = f"Name: {name}\nPhone: {num}"

# Generate QR code
img = qr.make(data)


# Save file
file_name = name + ".png"
img.save(file_name)

print("✅ Your file is successfully generated and saved as:", file_name)

# Open the image automatically
os.startfile(file_name)
