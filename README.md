# I2P(I) 2025 Final Project: Monster Go

Final Project Template for National Tsing Hua University Introduction to Programming (I) 114 Fall

This Project is inspired by classic pokemon game

## How to run it

You need **Python 3.12 or newer** from [python.org](https://www.python.org/downloads/) (older versions will not work) and an internet connection for the setup.

1. Download the game: on the GitHub page click **Code > Download ZIP** and unzip it, or run

   ```bash
   git clone https://github.com/SalmonRow/I2P_114006203.git
   ```

2. Open a terminal **in the folder that contains `main.py`**.

3. Set up (only the first time), then play:

   **Windows**

   ```powershell
   py -m venv venv
   venv\Scripts\python -m pip install -r requirements.txt
   venv\Scripts\python main.py
   ```

   **Mac**

   ```bash
   python3 -m venv venv
   venv/bin/python -m pip install -r requirements.txt
   venv/bin/python main.py
   ```

Next time, only the last line is needed. No server is needed to play alone.

Controls: WASD or arrow keys to walk, Shift to run, F to interact or fight, M for the map, Space to leave a finished battle. Scroll with the mouse wheel in long lists.

## Run the program as a module

    Must have main file inside it
    e.g. to run src/interface/components/button.py :
    ```bash
    python -m src.interface.components.button
    ```

## Setup Server for Online Play

1. Run The server
   ```bash
   python server.py
   ```
2. Run your client
   ```bash
   python main.py
   ```

You can run multiple client on a single computer.

Although it's not required, you may also share the server with your friends by configuring the ip address instead of using localhost.

## Assets Used

1. MyPixelWorld Special Packs

   Url: https://scarloxy.itch.io/mpwsp01

2. User Interface Essential Packs

   Url: https://crusenho.itch.io/complete-ui-essential-pack

3. Music

   Url: https://www.enls.eu/prelooped/
