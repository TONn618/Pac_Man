import time as t
import numpy as np
import pygame as pyg
import pickle

pyg.init()

'''y = []
for _ in range(31):
    y.append(x[:28])
    del x[:28]

with open('map_Data.pickle', "wb") as file:
    pickle.dump(y, file)'''

with open('map_data.pickle', "rb") as file:
    loaded_map = pickle.load(file)






class GameBoard:
    map_images = [pyg.transform.scale(pyg.image.load(f'IMAGES/{i}.png'), (25, 25))
                  for i in range(1, 18)]
    def __init__(self):
        pass

    def down_map(self):
                


class ScreenManager:
    screen = pyg.display.set_mode((700, 775))

        

class Ghost:
    pass


class Player:
    pass



class Tile:
    pass


#map_data의 index 는 [y, x] 형식
map_data = loaded_map
for y, row in enumerate(map_data):
    for x, data in enumerate(row):
        if data in ['p', 'n']:
            data = 0
        ScreenManager.screen.blit( GameBoard.map_images[int(data)-1], (x*25, y*25) )

pyg.display.flip()


