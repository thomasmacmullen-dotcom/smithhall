"""Smith Hall v0.11 Alpha 1: schematic first-floor geometry.

Coordinates are game units, not surveyed dimensions. Existing story areas
and Room 114 are retained. X increases east; Z increases north.
"""

NORTH_ROOMS = [
    ('115', -23), ('107', -8.5), ('105', 3.5),
    ('103', 16.5), ('101', 21.5),
]
NORTH_BOUNDS = [-30, -16, -1, 14, 19, 28]
SOUTH_ROOMS = [('114', -22), ('110', -6.5), ('108', 15)]
SOUTH_BOUNDS = [-30, -15, 2, 28]

# Preserve the existing story trigger rectangles.
ROOM_114_TRIGGER = (-29.7, -15.3, -14.7, -4.6)
ROOM_190_TRIGGER = (28.4, 42.6, -15.7, -4.6)
WEST_TRIGGER = (-46.7, -30.3, -2.2, 2.2)
SPAWN = (35, 0, 0)
