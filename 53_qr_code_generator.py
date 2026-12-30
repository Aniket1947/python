import qrcode

url=input("Enter the Url you want to make qr: ")
filename=input("Enter the name of qr you want to store:")

if not filename.endswith(".png"):
    filename=filename+".png"

img=qrcode.make(url)
img.save(filename)