import qrcode

urllink = input("Enter any url").strip()
filename = input("enter any filename ").strip()

obj = qrcode.QRCode(box_size =10 , border = 4)
obj.add_data(urllink)
image = obj.make_image(fill_color = 'black' , back_color='white')
image.save(filename)
print(f"the qr code present in the filename {filename}")
