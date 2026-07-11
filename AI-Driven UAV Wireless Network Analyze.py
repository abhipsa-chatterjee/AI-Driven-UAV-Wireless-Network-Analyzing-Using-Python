# AI-Driven UAV Wireless Network Analyzer

import pygame
import numpy as np
import cv2

from PIL import Image
from scipy.spatial import ConvexHull
from heapq import heappush, heappop

# ==========================================================
# INITIALIZATION
# ==========================================================

pygame.init()

WIDTH = 1200
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption(
    "AI UAV Wireless Network Analyzer"
)

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 28)

# ==========================================================
# COLORS
# ==========================================================

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 120, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)
DARK_RED = (120, 0, 0)

# ==========================================================
# LOAD MAP
# ==========================================================

image_path = "map1.png"

img = Image.open(image_path).convert("RGB")
img = img.resize((WIDTH, HEIGHT))

map_np = np.array(img)

gray = cv2.cvtColor(map_np, cv2.COLOR_RGB2GRAY)

map_surface = pygame.image.frombuffer(
    map_np.tobytes(),
    (WIDTH, HEIGHT),
    "RGB"
)

# ==========================================================
# OBSTACLE DETECTION
# ==========================================================

_, thresh = cv2.threshold(
    gray,
    60,
    255,
    cv2.THRESH_BINARY_INV
)

contours, _ = cv2.findContours(
    thresh,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

filtered_contours = []

for contour in contours:

    area = cv2.contourArea(contour)

    if area > 2500:

        filtered_contours.append(contour)

contours = filtered_contours

# ==========================================================
# GRID MAP
# ==========================================================

CELL_SIZE = 25

cols = WIDTH // CELL_SIZE
rows = HEIGHT // CELL_SIZE

grid = np.zeros((rows, cols))

# ==========================================================
# MARK OBSTACLES
# ==========================================================

for contour in contours:

    for row in range(rows):

        for col in range(cols):

            x = col * CELL_SIZE
            y = row * CELL_SIZE

            result = cv2.pointPolygonTest(
                contour,
                (x, y),
                False
            )

            if result >= 0:

                grid[row][col] = 1

# ==========================================================
# ACCESS POINT DATABASE
# ==========================================================

access_points = [

    {
        "ssid": "OfficeWiFi",
        "mac": "AA:BB:CC:11",
        "x": 200,
        "y": 150,
        "rogue": False,
        "detected": False
    },

    {
        "ssid": "CampusAP",
        "mac": "DD:EE:FF:22",
        "x": 900,
        "y": 200,
        "rogue": False,
        "detected": False
    },

    {
        "ssid": "LabNetwork",
        "mac": "GG:HH:II:33",
        "x": 950,
        "y": 650,
        "rogue": False,
        "detected": False
    },

    {
        "ssid": "FakeAP",
        "mac": "XX:YY:ZZ:99",
        "x": 600,
        "y": 450,
        "rogue": True,
        "detected": False
    }
]

# ==========================================================
# RSS CALCULATION
# ==========================================================

def calculate_rss(distance):

    power = 100
    attenuation = 0.12

    rss = power - attenuation * distance

    return max(0, int(rss))

# ==========================================================
# A* PATH PLANNING
# ==========================================================

def heuristic(a, b):

    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(start, goal):

    neighbors = [

        (0, 1),
        (1, 0),
        (0, -1),
        (-1, 0),

        (1, 1),
        (-1, -1),
        (1, -1),
        (-1, 1)
    ]

    close_set = set()

    came_from = {}

    gscore = {
        start: 0
    }

    fscore = {
        start: heuristic(start, goal)
    }

    open_set = []

    heappush(
        open_set,
        (fscore[start], start)
    )

    while open_set:

        current = heappop(open_set)[1]

        if current == goal:

            path = []

            while current in came_from:

                path.append(current)

                current = came_from[current]

            path.reverse()

            return path

        close_set.add(current)

        for i, j in neighbors:

            neighbor = (
                current[0] + i,
                current[1] + j
            )

            tentative_g_score = (
                gscore[current] + 1
            )

            if (
                0 <= neighbor[0] < cols
                and
                0 <= neighbor[1] < rows
            ):

                if grid[neighbor[1]][neighbor[0]] == 1:

                    continue

            else:

                continue

            if (
                neighbor in close_set
                and
                tentative_g_score >= gscore.get(neighbor, 0)
            ):

                continue

            if (
                tentative_g_score <
                gscore.get(neighbor, float("inf"))
            ):

                came_from[neighbor] = current

                gscore[neighbor] = tentative_g_score

                fscore[neighbor] = (
                    tentative_g_score +
                    heuristic(neighbor, goal)
                )

                heappush(
                    open_set,
                    (fscore[neighbor], neighbor)
                )

    return []

# ==========================================================
# COVERAGE PATH GENERATION
# ==========================================================

path_nodes = []

for row in range(2, rows - 2, 3):

    row_points = []

    for col in range(2, cols - 2):

        if grid[row][col] == 0:

            row_points.append((col, row))

    if row % 2 == 0:

        row_points.reverse()

    for node in row_points:

        if len(path_nodes) == 0:

            path_nodes.append(node)

        else:

            prev = path_nodes[-1]

            segment = astar(prev, node)

            for p in segment:

                path_nodes.append(p)

# ==========================================================
# CONVERT GRID PATH TO PIXELS
# ==========================================================

pixel_path = []

for node in path_nodes:

    x = node[0] * CELL_SIZE
    y = node[1] * CELL_SIZE

    pixel_path.append((x, y))

path_nodes = pixel_path

# ==========================================================
# SAFETY CHECK
# ==========================================================

if len(path_nodes) == 0:

    print("NO VALID PATH FOUND")

    pygame.quit()

    exit()

# ==========================================================
# UAV INITIALIZATION
# ==========================================================

path_index = 0

traversed_path = []

dead_zones = []

detected_rogues = []

# ==========================================================
# MAIN LOOP
# ==========================================================

running = True

while running:

    clock.tick(60)

    # ======================================================
    # EVENTS
    # ======================================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

    # ======================================================
    # KEYBOARD CONTROL
    # ======================================================

    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT]:

        if path_index < len(path_nodes) - 1:

            path_index += 1

    if keys[pygame.K_LEFT]:

        if path_index > 0:

            path_index -= 1

    drone_x, drone_y = path_nodes[path_index]

    traversed_path.append(
        (drone_x, drone_y)
    )

    # ======================================================
    # DRAW MAP
    # ======================================================

    screen.blit(map_surface, (0, 0))

    # ======================================================
    # DRAW OBSTACLES
    # ======================================================

    for contour in contours:

        if len(contour) > 5:

            points = contour[:, 0, :]

            try:

                hull = ConvexHull(points)

                hull_points = points[hull.vertices]

                pygame.draw.polygon(
                    screen,
                    DARK_RED,
                    hull_points
                )

                pygame.draw.polygon(
                    screen,
                    RED,
                    hull_points,
                    3
                )

            except:
                pass

    # ======================================================
    # DRAW FULL PATH
    # ======================================================

    if len(path_nodes) > 1:

        pygame.draw.lines(
            screen,
            CYAN,
            False,
            path_nodes,
            2
        )

    # ======================================================
    # DRAW TRAVERSED PATH
    # ======================================================

    if len(traversed_path) > 2:

        pygame.draw.lines(
            screen,
            YELLOW,
            False,
            traversed_path,
            4
        )

    # ======================================================
    # HEATMAP SURFACE
    # ======================================================

    heat_surface = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )

    DEAD_ZONE_THRESHOLD = 65

    max_rss = 0

    best_rss = -1

    best_ap = None

    # ======================================================
    # ACCESS POINT ANALYSIS
    # ======================================================

    for ap in access_points:

        ax = ap["x"]
        ay = ap["y"]

        distance = np.sqrt(
            (drone_x - ax) ** 2 +
            (drone_y - ay) ** 2
        )

        rss = calculate_rss(distance)

        max_rss = max(max_rss, rss)

        radius = int(max(20, rss * 2))

        color = (0, 255, 0, 35)

        if ap["rogue"] and ap["detected"]:

            color = (255, 0, 0, 60)

        pygame.draw.circle(
            heat_surface,
            color,
            (int(drone_x), int(drone_y)),
            radius
        )

        if rss > best_rss:

            best_rss = rss
            best_ap = ap

        # ==================================================
        # ROGUE DETECTION
        # ==================================================

        if ap["rogue"] and rss > 45:

            ap["detected"] = True

            rogue_info = (
                ap["ssid"],
                ap["x"],
                ap["y"]
            )

            if rogue_info not in detected_rogues:

                detected_rogues.append(
                    rogue_info
                )

    screen.blit(heat_surface, (0, 0))

    # ======================================================
    # DEAD ZONE DETECTION
    # ======================================================

    if max_rss < DEAD_ZONE_THRESHOLD:

        dead_zones.append(
            (int(drone_x), int(drone_y))
        )

    # ======================================================
    # DRAW DEAD ZONES
    # ======================================================

    for dz in dead_zones:

        pygame.draw.circle(
            screen,
            RED,
            dz,
            7
        )

        pygame.draw.circle(
            screen,
            WHITE,
            dz,
            12,
            2
        )

    # ======================================================
    # DRAW ACCESS POINTS
    # ======================================================

    for ap in access_points:

        ax = ap["x"]
        ay = ap["y"]

        color = BLUE

        if ap["rogue"] and ap["detected"]:

            color = ORANGE

        pygame.draw.circle(
            screen,
            color,
            (ax, ay),
            15
        )

        text = font.render(
            ap["ssid"],
            True,
            WHITE
        )

        screen.blit(
            text,
            (ax - 40, ay - 30)
        )

    # ======================================================
    # DRAW DETECTED ROGUES
    # ======================================================

    for rogue in detected_rogues:

        ssid, rx, ry = rogue

        pygame.draw.circle(
            screen,
            RED,
            (rx, ry),
            30,
            4
        )

        rogue_text = font.render(
            "ROGUE AP",
            True,
            RED
        )

        screen.blit(
            rogue_text,
            (rx - 50, ry - 50)
        )

    # ======================================================
    # DRAW UAV
    # ======================================================

    pygame.draw.circle(
        screen,
        YELLOW,
        (int(drone_x), int(drone_y)),
        12
    )

    pygame.draw.circle(
        screen,
        RED,
        (int(drone_x), int(drone_y)),
        45,
        2
    )

    # ======================================================
    # DASHBOARD
    # ======================================================

    panel = pygame.Surface((470, 430))

    panel.set_alpha(180)

    panel.fill((0, 0, 0))

    screen.blit(panel, (20, 20))

    title = font.render(
        "AI UAV NETWORK ANALYZER",
        True,
        WHITE
    )

    screen.blit(title, (40, 40))

    info = [

        f"Drone X : {int(drone_x)}",
        f"Drone Y : {int(drone_y)}",
        f"RSS : {best_rss}",
        f"Connected AP : {best_ap['ssid']}",
        f"Dead Zones : {len(dead_zones)}",
        f"Detected Rogue APs : {len(detected_rogues)}"
    ]

    y = 90

    for line in info:

        txt = font.render(
            line,
            True,
            GREEN
        )

        screen.blit(txt, (40, y))

        y += 35

    # ======================================================
    # ROGUE ALERT
    # ======================================================

    if len(detected_rogues) > 0:

        alert = font.render(
            "ROGUE ACCESS POINT DETECTED",
            True,
            RED
        )

        screen.blit(alert, (40, 320))

    # ======================================================
    # ROGUE LOCATION DISPLAY
    # ======================================================

    ry = 360

    for rogue in detected_rogues:

        ssid, rx, ryy = rogue

        location_text = font.render(
            f"{ssid} @ ({rx}, {ryy})",
            True,
            ORANGE
        )

        screen.blit(
            location_text,
            (40, ry)
        )

        ry += 30

    # ======================================================
    # CONTROLS
    # ======================================================

    controls = font.render(
        "RIGHT -> Forward | LEFT <- Backward",
        True,
        WHITE
    )

    screen.blit(
        controls,
        (WIDTH - 450, 30)
    )

    # ======================================================
    # DISPLAY UPDATE
    # ======================================================

    pygame.display.update()

# ==========================================================
# EXIT
# ==========================================================

pygame.quit()
