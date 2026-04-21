import random
import pygame
import math


class DBSCAN:
    def __init__(self, eps, min_samples):  # 1. Добавлены __
        self.eps = eps
        self.min_samples = min_samples

    def _get_neighbors(self, point_idx, points):
        neighbors = []
        x1, y1 = points[point_idx]

        for i, (x2, y2) in enumerate(points):
            # 2. Добавлен оператор возведения в степень **
            dist = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            if dist <= self.eps:
                neighbors.append(i)

        return neighbors

    def fit_predict(self, points):
        n = len(points)
        labels = [-1] * n
        cluster_id = 0

        for i in range(n):
            if labels[i] != -1:
                continue

            neighbors = self._get_neighbors(i, points)

            if len(neighbors) < self.min_samples:
                labels[i] = 0
                continue

            cluster_id += 1
            labels[i] = cluster_id

            seed_set = neighbors.copy()

            while seed_set:
                curr = seed_set.pop()

                if labels[curr] == 0:
                    labels[curr] = cluster_id

                if labels[curr] != -1:
                    continue

                labels[curr] = cluster_id

                curr_neighbors = self._get_neighbors(curr, points)

                if len(curr_neighbors) >= self.min_samples:
                    for n in curr_neighbors:
                        if labels[n] in [-1, 0]:
                            seed_set.append(n)

        return labels


def generate_points(center, eps=20, min_n=3, max_n=7):
    points = []
    for _ in range(random.randint(min_n, max_n)):
        x = center[0] + random.randint(-eps, eps)
        y = center[1] + random.randint(-eps, eps)
        points.append((x, y))
    return points


def main():
    pygame.init()
    screen = pygame.display.set_mode((1000, 600), pygame.RESIZABLE)
    screen.fill("white")

    points = []
    colors = ["yellow", "blue", "green", "cyan", "pink", "brown", "orange", "purple", "red"]

    mouse_down = False
    last_pos = None
    labels = None

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_down = True
                last_pos = event.pos
                points.append(event.pos)
                labels = None

            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                mouse_down = False

            elif event.type == pygame.MOUSEMOTION and mouse_down:
                if last_pos:
                    # 2. Добавлен оператор возведения в степень **
                    dist = math.sqrt((event.pos[0] - last_pos[0]) ** 2 +
                                     (event.pos[1] - last_pos[1]) ** 2)
                    if dist >= 20:
                        new_points = generate_points(event.pos)
                        points.extend(new_points)
                        last_pos = event.pos
                        labels = None

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_d and points:
                    dbscan = DBSCAN(eps=50, min_samples=3)
                    labels = dbscan.fit_predict(points)

                elif event.key == pygame.K_c:
                    points.clear()
                    labels = None
                    screen.fill("white")

        screen.fill("white")

        if labels is not None and len(labels) == len(points):
            for i, (x, y) in enumerate(points):
                if labels[i] > 0:  # Точка в кластере
                    color = colors[labels[i] % len(colors)]
                else:
                    color = "black"
                pygame.draw.circle(screen, color, (x, y), 5)
        else:
            for x, y in points:
                pygame.draw.circle(screen, "black", (x, y), 5)

        pygame.display.update()


if __name__ == "__main__":  # 3. Добавлены __
    main()