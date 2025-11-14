# I tried making Minecraft in Python… kinda worked 
from ursina import*
from ursina.prefabs.first_person_controller import FirstPersonController
game = Ursina()
player = FirstPersonController()
Sky(texture='sky_sunset')
boxes = []
for i in range(20):
    for j in range(20):
        box = Button(color=color.white, 
            model='cube', texture='grass.png', 
            position=(j,0,i), parent=scene, 
            origin_y=0.5)
        boxes.append(box)
def input(key):
    for box in boxes:
        if box.hovered:
            if key == 'left mouse down':
                new = Button(color=color.white,
                model='cube', texture='grass.png', 
         position=box.position + mouse.normal, 
                parent=scene, origin_y=0.5)
                boxes.append(new)
            elif key == 'right mouse down':
                boxes.remove(box)
                destroy(box)
game.run()                   