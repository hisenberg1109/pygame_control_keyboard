import pygame
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#将当前文件夹platform.py路径和图片文件名拼接成完整的路径
platform_image_path =os.path.join(BASE_DIR,'platform.png')
#通过完整的路径加载图片
platform_image = pygame.image.load(platform_image_path)

class platform(pygame.sprite.Sprite):
    def __init__(self, topleft_point,plat_length = 200):
        super().__init__()
        
        
        #创建一个 传入宽度 x 20 的空白图片面板
        #self.image = pygame.Surface((plat_length,20))#Surface 要大写，不然fill为白色

        #加载平台图片并缩放成这个大小，注意后面要写图片的大小参数
        self.image = pygame.transform.scale(platform_image,(plat_length,20))
        #平台的位置
        self.rect = self.image.get_rect(topleft = topleft_point)#?
