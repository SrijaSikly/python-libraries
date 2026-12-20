# Python Libraries

Small programs built while learning two Python libraries, pyfiglet and qrcode. The last one, `poster.py`, combines them.

## 1. What it does
`poster.py` prints a title as a big banner and a scannable QR code of a link underneath it, in the terminal.

## 2. The two libraries
- **pyfiglet** turns the title into big ASCII letters.
- **qrcode** builds the QR code from the link and prints it with text characters.

## 3. What you need installed first
- Python 3
- The two libraries:

      pip install -r requirements.txt

  (or `pip install pyfiglet "qrcode[pil]"`). A virtual environment is a good idea: `python3 -m venv venv` then `source venv/bin/activate`.

## 4. How to run it

    python3 poster.py SRIJA "https://github.com/SrijaSikly"

`SRIJA` is the title, and the link goes in quotes.

## 5. What the output looks like

     ____  ____  ___    _   _    
    / ___||  _ \|_ _|  | | / \   
    \___ \| |_) || |_  | |/ _ \  
     ___) |  _ < | | |_| / ___ \ 
    |____/|_| \_\___\___/_/   \_\
                                 
    
    █████████████████████████████████████
    █████████████████████████████████████
    ████ ▄▄▄▄▄ ██ █▄██▄█▀▄▄▄▀█ ▄▄▄▄▄ ████
    ████ █   █ ███ ▄▀▀▄▄▀▄ ███ █   █ ████
    ████ █▄▄▄█ █▀█ ▄▄██▀▀█▄▀▀█ █▄▄▄█ ████
    ████▄▄▄▄▄▄▄█▄█▄▀▄▀▄▀ ▀ ▀▄█▄▄▄▄▄▄▄████
    ████▄██▄▀ ▄▀ ▄▄█ ▀▄▀  ▀█ ▄▀▄█▀██▀████
    █████▄▄ ▀ ▄█ ▀▄▀█ ▄▄▀▄ ▄▀▄██ ▄  █████
    ████▄ ▀ █ ▄▄▄█▄██▀  ▀▄██▀ ▄██▄█▄▄████
    ████▀▀▄▄█▄▄▄▀▀▄ ▀▄▄▀█  █ ▀ ▄▄ ▄ ▄████
    █████▀▀▄▀ ▄ ▄█▀▀  ▀▀▀ ██ ▀▀ █▀█▄▀████
    ████▄█ ▀▀█▄▀▀▄ ▄▀█ ▄▄  █▀ █  ██  ████
    ████▄█████▄▄▀█ ▄██▀ ███  ▄▄▄ █ ▀▀████
    ████ ▄▄▄▄▄ █▀▀▀███▀▀▄███ █▄█ ▀▀▄█████
    ████ █   █ █▀ ▄ ▄▀█▀▄▄▀▀ ▄   ▀▀▄▀████
    ████ █▄▄▄█ ██▀ █▄█▄▄     ▀██ ▄▄▀▄████
    ████▄▄▄▄▄▄▄█▄█▄█▄▄█▄██▄█▄▄▄▄▄▄█▄█████
    █████████████████████████████████████
    ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀

## 6. What it can't do yet
- It is made for a dark terminal. The QR code is printed inverted (`invert=True`), so on a light terminal it may not scan.
- Long links make a big QR code that may not fit on a small terminal window.
- It does not check that the link is valid.
- It has no options for the banner font.
