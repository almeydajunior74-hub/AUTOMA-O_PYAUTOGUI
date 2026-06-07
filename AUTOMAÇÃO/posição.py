import pyautogui as pa
from time import sleep

sleep(3)
local=pa.position()
print(local)

import os
print(os.getcwd()) # sabe onde o pyton esta rodando