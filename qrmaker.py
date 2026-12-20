import sys  # gives access to the command line arguments
import qrcode  # the QR code library

if len(sys.argv) < 2:  # fewer than 2 items means no text was given after the script name
    print("Usage: python3 qrmaker.py TEXT [FILENAME]")  # tell the user how to run it
    sys.exit(1)  # stop the program, with a non-zero code meaning "something went wrong"

text = sys.argv[1]  # the first argument is the text or link to put inside the QR code
filename = sys.argv[2] if len(sys.argv) > 2 else "qr.png"  # the second argument is the output name, otherwise qr.png

img = qrcode.make(text)  # build the QR code image from the text
img.save(filename)  # write the image to a file
print("Saved", filename)  # confirm the file name so the user knows where to look
