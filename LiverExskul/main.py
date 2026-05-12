import pygame
import sys
import random

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Space shooter")

#background#
background = pygame.image.load("images.png")
Background = pygame.transform.scale(background, (WIDTH, HEIGHT))

#player#
Player = pygame.image.load("Xwing.PNG")
Player = pygame.transform.scale(Player, (80, 80))

#enemy#
Enemy = pygame.image.load("Flowey.png")
Enemy = pygame.transform.scale(Enemy, (80, 80))

#bullet#
bullet 