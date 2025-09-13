import socket
import json
import threading
import time
import random

width,height = 800,600
ball_speed =5
paddle_speed = 10


class GameServer:
    def __init__ (self,host = 'localhost', port=8080)
        self.server = socket.socket(scoket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((host,port))
        self.server.listen(2)
        print("Сервер запущений")