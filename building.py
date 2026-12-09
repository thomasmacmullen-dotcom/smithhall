"""First Floor: Smith Hall v0.11 Beta 2.

Approximate navigable interpretation of the supplied first-floor plan.
X increases east; Z increases north. Measurements are game units.
"""
from ursina import Entity, Text, color, load_texture
from furniture import furnish
from floorplan import NORTH_ROOMS, NORTH_BOUNDS, SOUTH_ROOMS, SOUTH_BOUNDS

WALL_HEIGHT = 3.5
GEOMETRY = []

BEIGE = color.rgb32(194, 180, 153)
CARPET = color.rgb32(70, 89, 100)
ROOM_FLOOR = color.rgb32(111, 119, 116)
TRIM = color.rgb32(91, 103, 112)
CEILING = color.rgb32(210, 207, 195)
DOOR_BROWN = color.rgb32(135, 88, 53)

# All textures are bundled locally. No external downloads or network access.
TEXTURES = {
    name: load_texture('textures/' + name + '.png')
    for name in ('paint_wall', 'carpet_blue', 'tile_floor', 'ceiling_tile',
                 'wood_laminate', 'desk_laminate', 'metal', 'whiteboard')
}

def finish_surface(entity, texture_name, tile=(1, 1)):
    entity.texture = TEXTURES[texture_name]
    entity.texture_scale = tile
    # Use a neutral tint so original colored blocks don't darken textures.
    entity.color = color.white
    return entity



def block(position, scale, tint, collider='box'):
    item = Entity(model='cube', position=position, scale=scale,
                  color=tint, collider=collider, double_sided=True)
    GEOMETRY.append(item)
    return item


def floor(x1, x2, z1, z2, tint=ROOM_FLOOR):
    surface = block(((x1+x2)/2, -.5, (z1+z2)/2),
                    (x2-x1, 1, z2-z1), tint)
    finish_surface(surface, 'carpet_blue' if tint == CARPET else 'tile_floor',
                   (max(1, (x2-x1)/3), max(1, (z2-z1)/3)))


def ceiling(x1, x2, z1, z2):
    surface = block(((x1+x2)/2, WALL_HEIGHT+.1, (z1+z2)/2),
                    (x2-x1, .2, z2-z1), CEILING, collider=None)
    finish_surface(surface, 'ceiling_tile',
                   (max(1, (x2-x1)/3), max(1, (z2-z1)/3)))


def wall_x(x1, x2, z):
    if x2-x1 > .05:
        surface = block(((x1+x2)/2, WALL_HEIGHT/2, z),
                        (x2-x1, WALL_HEIGHT, .25), BEIGE)
        finish_surface(surface, 'paint_wall', (max(1, (x2-x1)/3), 1.5))


def wall_z(z1, z2, x):
    if z2-z1 > .05:
        surface = block((x, WALL_HEIGHT/2, (z1+z2)/2),
                        (.25, WALL_HEIGHT, z2-z1), BEIGE)
        finish_surface(surface, 'paint_wall', (max(1, (z2-z1)/3), 1.5))


def sign(room, x, z, orientation='x'):
    """World-space plaques with unscaled, outward-facing text."""
    # Ursina text faces local -Z. Put the label beyond the plaque face.
    if orientation == 'x':
        side = -1 if z > 0 else 1
        px, pz = x, z + side*.19
        rotation = 0 if side == -1 else 180
    else:
        side = -1 if x > 0 else 1
        px, pz = x + side*.19, z
        rotation = 90 if side == -1 else -90
    width = max(1.0, len(room)*.115)
    anchor = Entity(position=(px,2.99,pz), rotation_y=rotation)
    plaque = Entity(parent=anchor, model='cube', scale=(width,.35,.07),
                    color=color.rgb32(38,47,53), collider=None)
    label = Text(parent=anchor, text=room, position=(0,0,-.055),
                 scale=7, origin=(0,0), color=color.white, billboard=False)
    GEOMETRY.extend((anchor,plaque,label))


class Door(Entity):
    """Sliding door. The opening is in the corresponding corridor wall."""
    def __init__(self, room, x, z, narrator, orientation='x'):
        self.orientation = orientation
        super().__init__(model='cube', position=(x, 1.35, z),
                         scale=(1.8, 2.7, .16) if orientation == 'x'
                         else (.16, 2.7, 1.8),
                         color=DOOR_BROWN, collider='box', double_sided=True)
        finish_surface(self, 'wood_laminate', (1, 2))
        # Local coordinates are scaled by the door; decoration follows the slide.
        Entity(parent=self, model='cube', position=(0, -.43, -.53),
               scale=(.82, .10, .05), color=color.rgb32(122, 132, 137),
               collider=None)
        Entity(parent=self, model='cube', position=(.32, 0, -.56),
               scale=(.055, .17, .07), color=color.rgb32(186, 190, 188),
               collider=None)
        self.room = room
        self.narrator = narrator
        self.is_open = False
        self.closed_x = x
        self.closed_z = z
        self.busy = False

    def player_in_opening(self, player):
        dx, dz = abs(player.x-self.closed_x), abs(player.z-self.closed_z)
        return (dx < 1.35 and dz < .85) if self.orientation == 'x' else (dx < .85 and dz < 1.35)

    def interact(self, player):
        if self.busy or (self.is_open and self.player_in_opening(player)):
            return False
        self.is_open = not self.is_open
        self.busy = True
        self.progress = 0.0
        self.collider = None
        if self.is_open:
            self.narrator('Room 114. You have arrived. That was suspiciously easy.' if self.room == '114'
                          else f'Room {self.room}. That was not in your instructions.')
        else:
            self.narrator(f'Room {self.room} is closed again.')
        return True

    def tick(self, dt, player):
        if not self.busy:
            return
        if not self.is_open and self.player_in_opening(player):
            self.is_open = True
            self.progress = 1.0-self.progress
        self.progress = min(1.0, self.progress + dt/.45)
        offset = 2.05*(self.progress if self.is_open else 1-self.progress)
        self.x = self.closed_x + (offset if self.orientation == 'x' else 0)
        self.z = self.closed_z + (offset if self.orientation == 'z' else 0)
        if self.progress >= 1:
            self.busy = False
            self.collider = None if self.is_open else 'box'

    def reset(self):
        self.is_open = False
        self.busy = False
        self.progress = 0.0
        self.x, self.z = self.closed_x, self.closed_z
        self.collider = 'box'


def doorway_on_horizontal_wall(room, x, z, narrator, doors):
    """Door in a wall running along X, centered at x."""
    # Header fills the space above the 2.7-high door.
    block((x, 3.1, z), (2, .8, .25), TRIM)
    door = Door(room, x, z, narrator, orientation='x')
    doors.append(door)
    sign(room, x, z)


def doorway_on_vertical_wall(room, x, z, narrator, doors):
    """Door in a wall running along Z, centered at z."""
    block((x, 3.1, z), (.25, .8, 2), TRIM)
    door = Door(room, x, z, narrator, orientation='z')
    doors.append(door)
    sign(room, x, z, orientation='z')


def horizontal_door_wall(x1, x2, z, room_positions, narrator, doors):
    left = x1
    for room, x in sorted(room_positions, key=lambda p: p[1]):
        wall_x(left, x-1, z)
        doorway_on_horizontal_wall(room, x, z, narrator, doors)
        left = x+1
    wall_x(left, x2, z)


def vertical_door_wall(z1, z2, x, room_positions, narrator, doors):
    bottom = z1
    for room, z in sorted(room_positions, key=lambda p: p[1]):
        wall_z(bottom, z-1, x)
        doorway_on_vertical_wall(room, x, z, narrator, doors)
        bottom = z+1
    wall_z(bottom, z2, x)


def build_main_corridor(narrator, doors):
    """Main corridor and classrooms, with enclosed exterior ends."""
    floor(-30, 28, -3, 3, CARPET)
    ceiling(-30, 28, -3, 3)
    horizontal_door_wall(-30, 28, 3, NORTH_ROOMS, narrator, doors)
    horizontal_door_wall(-30, 28, -3, SOUTH_ROOMS, narrator, doors)
    for bounds, z1, z2 in ((NORTH_BOUNDS, 3, 15),
                           (SOUTH_BOUNDS, -15, -3)):
        for a, b in zip(bounds, bounds[1:]):
            floor(a, b, z1, z2)
            ceiling(a, b, z1, z2)
        wall_x(bounds[0], bounds[-1], z2 if z1 > 0 else z1)
        for x in bounds:
            wall_z(z1, z2, x)
    # 105A and 101A are interior adjoining rooms, not corridor doors.
    horizontal_door_wall(-1, 14, 9, [('105A', 4)], narrator, doors)
    horizontal_door_wall(19, 28, 9, [('101A', 23)], narrator, doors)


def build_stairs(x, z, direction, count=9):
    """Visible stair flight, landing and rails; upper access is blocked."""
    concrete = color.rgb32(155, 155, 150)
    rail = color.rgb32(90, 98, 105)
    for i in range(count):
        h = .17 * (i + 1)
        step_z = z + direction * i * .32
        block((x, h / 2, step_z), (2.0, h, .32), concrete)
        block((x, h + .015, step_z), (2.02, .03, .055), rail, collider=None)
        if i % 2 == 0:
            for dx in (-1.04, 1.04):
                block((x + dx, h + .45, step_z), (.06, .9, .06), rail, collider=None)
    h = .17 * count
    end = z + direction * (count * .32 + .42)
    block((x, h / 2, end), (2.1, h, 1.16), concrete)
    for dx in (-1.04, 1.04):
        for i in range(count):
            block((x + dx, .17 * (i + 1) + .9, z + direction * i * .32),
                  (.09, .09, .34), rail, collider=None)
    for dx in (-1.04, 1.04):
        block((x + dx, h + .9, end), (.09, .09, 1.16), rail, collider=None)
        block((x + dx, h + .45, end), (.07, .9, .07), rail, collider=None)
    block((x, h + .65, end + direction * .52), (2.1, 1.3, .12), rail)


def build_elevator_facade():
    """Decorative first-floor elevator; call controller remains unchanged."""
    global elevator_lamp
    metal = color.rgb32(155,168,176)
    dark = color.rgb32(48,57,64)
    block((37,1.35,6.79),(2.28,2.7,.10),dark,collider=None)
    for x in (36.43,37.57):
        finish_surface(block((x,1.35,6.68),(1.10,2.7,.12),metal,collider=None),'metal')
    block((37,1.35,6.61),(.035,2.7,.025),dark,collider=None)
    for x in (35.80,38.20):
        block((x,1.4,6.62),(.10,2.8,.18),dark,collider=None)
    block((37,2.77,6.62),(2.50,.10,.18),dark,collider=None)
    block((38.55,1.25,6.65),(.28,.48,.12),dark,collider=None)
    elevator_lamp = block((38.55,1.35,6.57),(.14,.14,.04),metal,collider=None)
    block((38.55,1.15,6.57),(.14,.14,.04),metal,collider=None)
    for y, direction in ((1.35,1),(1.15,-1)):
        for i in range(4):
            block((38.55,y+direction*(.045-i*.025),6.54),(.025+i*.025,.023,.012),dark,collider=None)
    sign('ELEVATOR',37,7)
    block((37,3.30,6.65),(.46,.24,.10),dark,collider=None)
    # Seven-segment numeral, independent of world-space font rendering.
    block((37.045,3.35,6.585),(.035,.085,.015),color.rgb32(245,200,90),collider=None)
    block((37.045,3.25,6.585),(.035,.085,.015),color.rgb32(245,200,90),collider=None)


def build_west_wing(narrator, doors):
    """Western suite with central Room 120 and a reserved stairwell."""
    floor(-47, -30, -2.5, 2.5, CARPET)
    ceiling(-47, -30, -2.5, 2.5)
    wall_z(-2.5, 2.5, -47)
    # Close the shoulders where the narrower west passage meets 199D.
    wall_z(-3, -2.5, -30)
    wall_z(2.5, 3, -30)

    # Room 120 is a central suite with access to its adjoining rooms.
    floor(-47, -30, 2.5, 10)
    ceiling(-47, -30, 2.5, 10)
    horizontal_door_wall(-47, -30, 2.5, [('120', -38)], narrator, doors)
    wall_x(-47, -30, 10)
    wall_z(2.5, 10, -47)
    wall_z(2.5, 10, -30)
    vertical_door_wall(2.5, 10, -41, [('120C', 4.5)], narrator, doors)
    horizontal_door_wall(-47, -41, 6.5, [('120D', -44)], narrator, doors)
    horizontal_door_wall(-41, -35, 7, [('120F', -38)], narrator, doors)
    vertical_door_wall(2.5, 10, -35, [('120G', 5)], narrator, doors)

    floor(-47, -30, -10, -2.5)
    ceiling(-47, -30, -10, -2.5)
    horizontal_door_wall(-47, -30, -2.5,
                         [('120B WC', -44), ('120A', -38), ('199E', -32.5)],
                         narrator, doors)
    wall_x(-47, -30, -10)
    for x in (-47, -41, -35, -30):
        wall_z(-10, -2.5, x)
    build_stairs(-32.5, -5.1, -1)


def build_east_lobby(narrator, doors):
    """East junction, irregular Room 190, and reserved circulation spaces."""
    floor(28, 43, -3, 7, CARPET)
    ceiling(28, 43, -3, 7)
    wall_z(3, 7, 28)
    vertical_door_wall(-3, 7, 43, [('East Stair', 4)], narrator, doors)
    horizontal_door_wall(28, 43, 7, [('199C', 32)], narrator, doors)
    build_elevator_facade()

    # North-east passage and enclosed elevator/stair access shells.
    floor(28, 43, 7, 11, CARPET)
    ceiling(28, 43, 7, 11)
    wall_x(28, 43, 11)
    wall_z(7, 11, 28)
    floor(43, 49, 2, 11)
    ceiling(43, 49, 2, 11)
    wall_z(2, 11, 49)
    wall_x(43, 49, 11)
    wall_z(7, 11, 43)
    wall_z(6, 7, 43)
    wall_x(43, 49, 6)
    # Independent stair access from the lobby.
    # The flight runs north within the southern stair enclosure.
    build_stairs(47.3, 3.0, 1, count=5)

    # Room 190 retains the old trigger rectangle and expands eastward.
    floor(28, 43, -16, -3)
    ceiling(28, 43, -16, -3)
    floor(43, 49, -12, 2)
    ceiling(43, 49, -12, 2)
    wall_x(28, 43, -16)
    wall_z(-16, -3, 28)
    wall_z(-16, -12, 43)
    wall_x(43, 49, -12)
    wall_z(-12, 2, 49)
    wall_x(43, 49, 2)
    horizontal_door_wall(28, 43, -3, [('190', 35)], narrator, doors)
    # Open connection between the two portions of Room 190.
    # Lobby wall already separates the conference extension.


def build_room_114():
    """Low-poly classroom inside the existing south-west Room 114 shell.

    The shell is x=-30..-15, z=-15..-3. Keep the door at (-22,-3)
    and its entry aisle clear so the player can walk inside.
    """
    desk_wood = color.rgb32(139, 112, 81)
    metal = color.rgb32(78, 84, 88)
    chair_blue = color.rgb32(54, 76, 94)
    board_white = color.rgb32(230, 232, 222)

    # Whiteboard on the south wall, facing toward the door.
    finish_surface(block((-22.5, 2.05, -14.80), (6.8, 1.35, .12),
                         board_white, collider=None), 'whiteboard')
    block((-22.5, 1.32, -14.68), (7.0, .06, .18), metal, collider=None)

    # Instructor podium and desk near the front (south) wall.
    finish_surface(block((-26.4, .92, -12.8), (1.4, .12, .8), desk_wood), 'desk_laminate')
    block((-26.4, .47, -12.8), (.9, .85, .55), metal)

    # Two rows of student tables with clear space at the entrance.
    # All furniture remains well south of the door at z=-3.
    for x in (-27.4, -23.8, -20.2, -16.9):
        for z in (-10.2, -7.3):
            finish_surface(block((x, .76, z), (1.75, .12, .85), desk_wood), 'desk_laminate')
            for dx in (-.69, .69):
                block((x + dx, .36, z), (.10, .7, .10), metal)
            # Chair placed behind each table toward the door.
            block((x, .43, z + .83), (.73, .15, .65), chair_blue)
            block((x, .82, z + 1.12), (.73, .84, .12), chair_blue)

    # Retro wall clock, mounted on the classroom's west wall.
    block((-29.82, 2.65, -10.5), (.09, .58, .58),
          color.rgb32(220, 218, 203), collider=None)


def build_hall_atmosphere():
    """Fluorescent fixtures and modest institutional hallway details."""
    fixture = color.rgb32(228, 224, 191)
    frame = color.rgb32(111, 119, 121)
    bulletin = color.rgb32(115, 84, 55)

    # Ceiling underside is at y=3.5. Fixtures hang just below it.
    for x in range(-27, 28, 7):
        block((x, 3.43, 0), (2.7, .08, .72), frame, collider=None)
        block((x, 3.37, 0), (2.5, .035, .56), fixture, collider=None)

    # Smaller fixtures in the lobby and classroom.
    for x, z in ((35, 1.5), (35, 4.8),
                 (-26, -9), (-19, -9)):
        block((x, 3.43, z), (2.4, .08, .7), frame, collider=None)
        block((x, 3.37, z), (2.2, .035, .54), fixture, collider=None)

    # Additional room fixtures use the same inexpensive static geometry.
    for x,z in ((-9,8),(-9,12),(-23,8),(-23,12),(12,-9),(22,-9),(-7,-9),(35,-9),(35,-13),(-38,0),(32,9)):
        block((x,3.43,z),(2.4,.08,.7),frame,collider=None)
        block((x,3.35,z),(2.2,.035,.54),fixture,collider=None)

    # Soft glow plates create the impression of illuminated fluorescent panels.
    # No realtime shadows: the late-1990s appearance stays inexpensive to render.
    for x in range(-27, 28, 7):
        block((x, 3.325, 0), (2.36, .012, .48),
              color.rgb32(255, 249, 211), collider=None)
    for x, z in ((35, 1.5), (35, 4.8), (-26, -9), (-19, -9)):
        block((x, 3.325, z), (2.05, .012, .46),
              color.rgb32(255, 249, 211), collider=None)

    # Bulletin board in a wall stretch between north-side doorways.
    block((-15.1, 1.85, 2.81), (2.5, 1.2, .10), bulletin,
          collider=None)
    for x, y in ((-15.8, 1.9), (-15.0, 2.0), (-14.2, 1.7)):
        block((x, y, 2.73), (.55, .7, .025),
              color.rgb32(218, 216, 195), collider=None)

    # Printed notices on the existing bulletin board, facing the corridor.
    for x,y in ((-15.8,1.9),(-15.0,2.0),(-14.2,1.7)):
        for dy in (-.12,-.04,.04,.12):
            block((x,y+dy,2.71),(.34,.018,.008),frame,collider=None)

    # Trim follows actual wall spans, leaving every door opening clear.
    for x1,x2,z,rooms in ((-30,28,3,NORTH_ROOMS),(-30,28,-3,SOUTH_ROOMS),
                           (-47,-30,2.5,[('120',-38)]),
                           (-47,-30,-2.5,[('WC',-44),('120A',-38),('199E',-32.5)]),
                           (28,43,-3,[('190',35)]),(28,43,7,[('199C',32)])):
        cursor = x1
        face = z - (.19 if z>0 else -.19)
        for _,x in sorted(rooms,key=lambda item:item[1]):
            if x-1>cursor:
                block(((cursor+x-1)/2,.11,face),(x-1-cursor,.22,.10),frame,collider=None)
            cursor=x+1
        if x2>cursor:
            block(((cursor+x2)/2,.11,face),(x2-cursor,.22,.10),frame,collider=None)


def build_refinements():
    """Low-poly fixtures; keep the central circulation paths clear."""
    steel = color.rgb32(145, 155, 160)
    dark = color.rgb32(45, 60, 65)
    white = color.rgb32(230, 232, 225)
    red = color.rgb32(175, 35, 30)
    # Drinking fountain on an uninterrupted corridor wall.
    finish_surface(block((0, .68, 2.55), (.65, .9, .55), steel), 'metal')
    block((0, 1.14, 2.55), (.75, .12, .62), steel)
    block((0, 1.24, 2.7), (.07, .16, .07), dark, collider=None)
    # Wall-mounted extinguishers and wayfinding plaques.
    for x in (-12, 24):
        block((x, 1.05, -2.65), (.25, .62, .23), red, collider=None)
        block((x, 1.4, -2.65), (.15, .12, .15), dark, collider=None)
    sign('WEST / 120', -28, 3)
    sign('EAST / 190', 26, 3)
    # Integrated decorative entrance; existing exterior collision wall retained.
    glass = color.rgb32(105,145,160)
    for z in (-1.0,1.0):
        block((42.70,1.35,z),(.12,2.7,1.85),glass,collider=None)
        for zz in (z-.9,z+.9):
            block((42.59,1.35,zz),(.14,2.7,.08),steel,collider=None)
        for y in (.08,1.15,2.65):
            block((42.58,y,z),(.14,.08,1.85),steel,collider=None)
        block((42.47,1.15,z+(.55 if z<0 else -.55)),(.12,.07,.42),white,collider=None)
        # Subtle reflected strips suggest glazing without exposing the sealed wall.
        block((42.625,1.95,z-.48),(.012,.85,.07),color.rgb32(155,185,195),collider=None)
    sign('EXIT',43,0,orientation='z')
    block((41.65,.012,0),(2.0,.024,3.6),dark,collider=None)
    sign('SMITH HALL', 40, 7)
    # Provisional restroom in 120B; not a claim about the original blueprint.
    for x in (-45.6, -43.1):
        block((x, .4, -9.0), (.62, .8, .7), white)
        block((x, .78, -8.65), (.65, .12, .85), white)
        block((x, .95, -9.35), (.65, .6, .28), white)
    block((-44.4, 1.05, -8.8), (.12, 2.1, 2.0), dark)
    for x in (-45.7, -43.8):
        block((x, .78, -4.2), (.85, .16, .65), white)
        block((x, .4, -4.2), (.22, .7, .22), white)
        block((x, 1.0, -4.45), (.08, .22, .08), steel, collider=None)
    block((-44.75, 1.65, -3.8), (2.8, .8, .06),
          color.rgb32(155, 185, 195), collider=None)


def build(narrator):
    """Return every interactive door for main.py."""
    GEOMETRY.clear()
    doors = []
    build_main_corridor(narrator, doors)
    build_west_wing(narrator, doors)
    build_east_lobby(narrator, doors)
    build_room_114()
    build_hall_atmosphere()
    build_refinements()
    furnish(block, finish_surface)
    print(f'Smith Hall v0.11 Beta 2 built: {len(doors)} doors, {len(GEOMETRY)} static pieces')
    return doors
