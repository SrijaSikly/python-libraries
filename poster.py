import sys  # access the command line arguments
import qrcode  # makes the QR code
from pyfiglet import Figlet  # makes the big banner

if len(sys.argv) < 3:  # script name + title + link means we need at least 3 items
    print("Usage: python3 poster.py TITLE LINK")  # explain how to run it
    sys.exit(1)  # stop with a non-zero code meaning "something went wrong"

title = sys.argv[1]  # first argument: the banner text
link = sys.argv[2]  # second argument: the link for the QR code

print(Figlet().renderText(title))  # print the title as a big banner
qr = qrcode.QRCode()  # create an empty QR code object
qr.add_data(link)  # put the link inside it
qr.make(fit=True)  # work out the smallest QR size that fits the data
qr.print_ascii(invert=True)  # draw the QR code in the terminal using text characters
