"""Schematic navigation overlay. Uses game coordinates, not a surveyed plan."""
from ursina import Entity, Text, camera, color

class FloorMap:
    def __init__(self, doors):
        self.root = Entity(parent=camera.ui, enabled=False)
        Entity(parent=self.root, model='quad', scale=(.86,.46),
               color=color.rgba(18,24,30,235), z=.1)
        Text(parent=self.root, text='SMITH HALL | FIRST FLOOR | F2 close',
             position=(-.39,.19), scale=.9)
        self.rooms = [
            (-47,-30,-2.5,2.5,'WEST'),(-30,28,-3,3,'199D'),
            (28,43,-3,7,'199'),(-30,-16,3,15,'115'),
            (-16,-1,3,15,'107'),(-1,14,3,9,'105'),
            (-1,14,9,15,'105A'),(14,19,3,15,'103'),
            (19,28,3,9,'101'),(19,28,9,15,'101A'),
            (-30,-15,-15,-3,'114'),(-15,2,-15,-3,'110'),
            (2,28,-15,-3,'108'),(28,43,-16,-3,'190'),
            (43,49,-12,2,'190'),(-47,-41,2.5,6.5,'120C'),(-47,-41,6.5,10,'120D'),
            (-41,-35,2.5,7,'120'),(-41,-35,7,10,'120F'),(-35,-30,2.5,10,'120G'),
            (-47,-41,-10,-2.5,'WC'),(-41,-35,-10,-2.5,'120A'),
            (-35,-30,-10,-2.5,'199E'),(28,43,7,11,'199C'),
            (43,49,2,6,'STAIR'),(43,49,6,11,'CORE')]
        self.objectives = {}
        self.last_story_state = None
        for a,b,c,d,label in self.rooms:
            x,y=self.project((a+b)/2,(c+d)/2)
            tile = Entity(parent=self.root, model='quad', position=(x,y,.04),
                   scale=((b-a)*.0075-.002,(d-c)*.0075-.002),
                   color=color.rgb32(65,89,105))
            if label in ('114','190'):
                self.objectives.setdefault(label, []).append(tile)
            Text(parent=self.root,text=label,position=(x,y,0),
                 origin=(0,0),scale=.52,color=color.white)
        for door in doors:
            x,y=self.project(door.closed_x,door.closed_z)
            Entity(parent=self.root,model='quad',position=(x,y,-.02),
                   scale=(.014,.003) if door.orientation=='x' else (.003,.014),color=color.white)
        x,y=self.project(37,6.7)
        Text(parent=self.root,text='LIFT',position=(x,y,-.02),scale=.42,origin=(0,0))
        self.marker=Entity(parent=self.root,model='quad',
                           scale=(.012,.012),color=color.yellow,z=-.05)
        Entity(parent=self.marker,model='quad',position=(0,.8,-.01),scale=(.28,1.2),color=color.yellow)
        Text(parent=self.root,text='Yellow = you | Gold = objective | North is up',
             position=(-.39,-.20),scale=.65)

    @staticmethod
    def project(x,z):
        return (x-1)*.0075,z*.0075

    def toggle(self):
        self.root.enabled=not self.root.enabled

    def update(self,player,story_state):
        if not self.root.enabled:
            return
        self.marker.x,self.marker.y=self.project(player.x,player.z)
        self.marker.rotation_z=player.rotation_y
        if story_state == self.last_story_state:
            return
        self.last_story_state = story_state
        for label,tiles in self.objectives.items():
            active=(label=='114' and story_state=='FIND_114') or (label=='190' and story_state=='GO_TO_190')
            for tile in tiles:
                tile.color=color.rgb32(128,106,54) if active else color.rgb32(65,89,105)
