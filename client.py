from pygame import *
import socket
import json
from threading import Thread

width, height = 800,600

init()

screen = display.set_mode((width, height))
clock = time.Clock()
display.set_caption("Пінг-понг")
game_over = False
def connect_to_server():
    while True:
        try:
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.connect(('localhost', 8080))
            buffer = ""
            game_state = {}
            my_id = int(client.recv(24).decode())
            return my_id, game_state, buffer, client
        except:
            pass
def receive():
    global buffer, game_state, game_over
    while not game_over:
        try:
            data = client.recv(1024).decode()
            buffer += data
            while "\n" in buffer:
                packet, buffer = buffer.split("\n",1)
                if packet.strip():
                    game_state = json.loads(packet)
        except:
            game_state["winner"] = -1
            break
font_win = font.Font(None, 72)
font_main = font.Font(None,36)
winnner = None
you_winner = None
game_over = False
my_id, game_state, buffer, client = connect_to_server()

Thread(target=receive,deamon=True).start()




while True:
    for e in event.get():
        if e.type == QUIT:
            exit()
    if "countdown" in game_state and game_state["countdown"]>0:
        screen.fill((0,0,0))
        countdown_text = font.font(None,72).render(str(game_state["countdown"]),True, (255,255,255))
        screen.blit(countdown_text,(400,300))
        display.uptade()
        continue
    if "winner" in game_state and game_state["winner"] is not None:
        screen.fill(255,20,20)
        if you_winner is None:
            if game_state["winner"] == my_id:
                you_winner = True
            else:
                you_winner = False
        if you_winner:
            text = "Ти переміг!"
        else:
            text='Ти програв'
        win_text = font.win.render(text,True,(213,215,153))
        text_rect = win_text.get_rect(center=(400,300))
        screen.blit(win_text, text_rect)

        text = font_win.render('К- рестарт ', True, (255,100,33))
        text_rect = win_text.get_rect(center=(400,300))
        screen.blit(win_text, text_rect)
        display.update()
        continue
    if game_state:
        screen.fill((30,30,30))
        draw.rect(screen,(0,255,0), (20,game_state['paddles']["0"],20,100))
        draw.rect(screen,(255,0,255), (760,game_state['paddles']["0"],20,100))
        draw.circle(screen,(255,255,255), (game_state['ball']['x'],game_state['ball']['y']))
        score_text = font_main.render(f"{game_state['scores][0]} :  {game_state['scores][1]} ",True,(255,255,255))
        screen.blit(score_text,(400,20))

    else:
        waiting_text = font_main.render(f"Щчікування гравців...", True,(255,255,255))
        screen.blit(waiting_text,(400,20))
        keys = key.get_pressed()
        if keys[K_w]:
            client.send(b"UP")
        if keys[K_s]:
            client.send(b"DOWN")



    display.update()
    clock.tick(60)
