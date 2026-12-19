import sys  # gives access to the command line arguments
from pyfiglet import Figlet  # the banner library

if len(sys.argv) < 2:  # sys.argv[0] is the script name, so fewer than 2 means no text was given
    print("Usage: python3 banner.py TEXT [FONT]")  # tell the user how to run it
    sys.exit(1)  # stop the program, with a non-zero code meaning "something went wrong"

text = sys.argv[1]  # the first argument after the script name is the text
font = sys.argv[2] if len(sys.argv) > 2 else "slant"  # use the second argument as the font if present, otherwise slant

f = Figlet(font=font)  # create a Figlet object that renders in the chosen font
print(f.renderText(text))  # turn the text into a banner and print it
