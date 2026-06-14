import qrcode
from pyzbar.pyzbar import decode
from PIL import Image

while True:
    print("\n===== QR Code Generator & Scanner =====")
    print("1. Generate QR")
    print("2. Scan QR")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        text = input("Enter Text/URL: ")

        qr = qrcode.make(text)
        qr.save("generated_qr.png")

        print("QR Generated Successfully!")
        print("Saved as generated_qr.png")

    elif choice == "2":
        try:
            img = Image.open("generated_qr.png")

            result = decode(img)

            if result:
                for item in result:
                    print("QR Data:", item.data.decode("utf-8"))
            else:
                print("No QR Code Found!")

        except FileNotFoundError:
            print("generated_qr.png not found!")

    elif choice == "3":
        print("Program Closed")
        break

    else:
        print("Invalid Choice!")