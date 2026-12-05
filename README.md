# CSCI-339-Multiplayer-Server

A simple multiplayer game built to explore how multiple computers communicate in real time.

## Prerequisites

- Python 3.10 or newer

## Setup

- (recommended) create a virtual environment to install dependencies 
- python -m pip install -r requirements.txt

## Running the game

- If dependencies were installed in a virtual environment, activate first and proceed
- On one computer, run 'python game_server.py' in a terminal
- On another computer, run 'python player_client <server_ip> <player_name>'
- replace <server_ip> with the ip address of the computer the server is running on, and replace <player_name> with a name for that player