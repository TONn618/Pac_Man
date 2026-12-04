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


class GameBoard:
    MAP_IMAGES = [pyg.transform.scale(pyg.image.load(f'IMAGES/{i}.png'), (25, 25))
                  for i in range(0, 18)]

    
    def __init__(self):
        pass

    def load_map(self):
        with open('map_data.pickle', 'rb') as file:
            self.map_data = pickle.load(file)


class ScreenManager:
    screen = pyg.display.set_mode((700, 775))


    @classmethod
    def render_basic_map(cls, map_data):
        for y, row in enumerate(map_data):
            for x, data in enumerate(row):
                if data in ['p', 'n']:
                    continue
                cls.screen.blit( GameBoard.MAP_IMAGES[int(data)], (x*25, y*25) )

        

class Ghost:
    pass


class Player:
    pass



class Tile:
    pass


GB = GameBoard()
GB.load_map()
#map_data의 index 는 [y, x] 형식
ScreenManager.render_basic_map(GB.map_data)

pyg.display.flip()
