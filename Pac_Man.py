import time as t
import numpy as np
import pygame as pyg
import pickle


'''대전제
모든 moving 관련 테스트는 Player.move 함수가 실행되기 전을 기준으로 한다.'''

pyg.init()


'''y = []
for _ in range(31):
    y.append(list(map(int, x[:28])))
    del x[:28]

with open('map_Data.pickle', "wb") as file:     #map_data를 변경할 일이 생기면 데이터를 맨 위에 쓰고 이걸 한 번 돌리면 map_data.pickle에 변경점이 저장된다.
    pickle.dump(y, file)'''





class GameBoard:
    TERRAIN_IMAGES = [pyg.transform.scale(pyg.image.load(f'IMAGES/Terrains/{i}.png'), (25, 25)) #벽과 길 이미지
                  for i in range(0, 19)]
    ITEM_LIST = ['coin', 'power']  #아이템을 추가해야 한다면 이 리스트에 항목만 추가하면 된다.
                                  #ㄴimage 파일에 미리 추가해놓는건 당연
    ITEM_IMAGES = dict(zip(ITEM_LIST, [pyg.transform.scale(
                pyg.image.load(f'IMAGES/Items/{item}.png'), (25, 25)) for item in ITEM_LIST]))


    def __init__(self):
        self.decimal_mapdata = None    #map_data.txt에 있는 데이터와 동일한 raw data
        self.tiles = []         #map_data를 통해 Tile instances들로 채워진 factured data
                                #ㄴ실제 게임계산에 쓰일 data는 이친구임
        self.item_tiles = set() #rendering 과정에 is_item을 구분할 때 검사할 필요없는 벽을 제외한 tiles set   즉, only for rendering


    def reset_board(self):
        with open('map_data.pickle', 'rb') as file:     #pickl 파일에서 decemal raw_map_data 불러오기
            self.decimal_mapdata = pickle.load(file)

        for row in self.decimal_mapdata:                       #raw data에서 tile instance로 변환된 list인 tiles 형성하기
            row_tiles = []                              #ㄴ추후 게임 재시작 등 초기 맵 리콜이 필요할 시점을 고려해서 map_data와 tiles 둘 다 속성으로 저장해둠
            for data in row:
                tile = Tile(data)
                row_tiles.append(tile)
                if not tile.item is None:
                    self.item_tiles.append(tile)

            self.tiles.append(row_tiles)
#decemal_data : 초기 맵 리콜, 십진수로 저장된 TERRAIN IMAGE를 불러오기 위함
#tiles        : 실질 계산식에 사용되는 객체가 들어있음



class ScreenManager:
    screen = pyg.display.set_mode((700, 775))


    @classmethod
    def render_terrain(cls, decemal_data):          #어차피 벽과 길을 동시에 그리는 건 한 번 밖에 없고
        for y, row in enumerate(decemal_data):      #이후론 타 함수에서 tiles만 새로 그리면 되서 이 함수는 사실상 일회성임
            for x, data in enumerate(row):          #따라서 decemal_mapdata를 이용함
                if data == 1 or data == 19:
                    data = 0
                cls.screen.blit( GameBoard.TERRAIN_IMAGES[data], (x*25, y*25) )


    def render_items(cls, item_tiles):


        






class Ghost:
    pass








class Player:
    def __init__(self):
        self.coords = [23, 13]
        self.powered = False



class Tile:
    def __init__(self, tile_num, y, x):
        self.
        self.is_wall = False
        self.item = None
        self.tile_num = tile_num
        if tile_num > 1 and tile_num < 19:
            self.is_wall = True
        elif tile_num == 19:
            self.item = 'power'
        elif tile_num == 1:
            self.item = 'coin'




#Main Loop
GB = GameBoard()
GB.reset_board()
#map_data의 index 는 [y, x] 형식
ScreenManager.render_terrain(GB.decimal_mapdata)
pyg.display.flip()


running = True
while running:
    for event in pyg.event.get():
        if event.type == pyg.QUIT:
            running = False

    keys = pyg.key.get_pressed()
    if keys[pyg.K_w]:
        direction = [-1, 0]
    elif keys[pyg.K_a]:
        direction = [0, -1]
    elif keys[pyg.K_s]:
        direction = [1, 0]
    elif keys[pyg.K_d]:
        direction = [0, 1]
