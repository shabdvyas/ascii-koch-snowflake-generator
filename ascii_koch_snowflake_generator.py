# Koch Snowflake ASCII Generator
# Recursive segment subdivision rasterised onto a character grid.
import math

def rotate(px, py, angle_degrees):
    a = math.radians(angle_degrees)
    return (px * math.cos(a) - py * math.sin(a),
            px * math.sin(a) + py * math.cos(a))

def koch_segment(p1, p2, depth):
    if depth == 0:
        return [p1, p2]
    dx, dy = (p2[0] - p1[0]) / 3, (p2[1] - p1[1]) / 3
    a = (p1[0] + dx, p1[1] + dy)
    b = (p1[0] + 2 * dx, p1[1] + 2 * dy)
    rx, ry = rotate(dx, dy, -60)
    peak = (a[0] + rx, a[1] + ry)
    points = []
    for start, end in [(p1, a), (a, peak), (peak, b), (b, p2)]:
        segment = koch_segment(start, end, depth - 1)
        points.extend(segment[:-1])
    points.append(p2)
    return points

def snowflake_points(depth=3):
    corners = [(0.5, 0.05), (0.95, 0.85), (0.05, 0.85)]
    points = []
    for i in range(3):
        side = koch_segment(corners[i], corners[(i + 1) % 3], depth)
        points.extend(side[:-1])
    return points

def bresenham(x0, y0, x1, y1):
    points, dx, dy = [], abs(x1 - x0), -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        points.append((x0, y0))
        if x0 == x1 and y0 == y1:
            return points
        e2 = 2 * err
        if e2 >= dy:
            err += dy; x0 += sx
        if e2 <= dx:
            err += dx; y0 += sy

def render(points, width=72, height=34, char="*", close=True):
    grid = [[" "] * width for _ in range(height)]
    scaled = [(int(x * (width - 1)), int(y * (height - 1))) for x, y in points]
    pairs = list(zip(scaled, scaled[1:]))
    if close and scaled:
        pairs.append((scaled[-1], scaled[0]))
    for (x0, y0), (x1, y1) in pairs:
        for x, y in bresenham(x0, y0, x1, y1):
            if 0 <= x < width and 0 <= y < height:
                grid[y][x] = char
    return ["".join(row).rstrip() for row in grid]

def stats(depth):
    segments = 3 * (4 ** depth)
    perimeter = segments * (1 / 3) ** depth
    area_ratio = 1 + sum((3 / 5) * (4 / 9) ** i for i in range(1, depth + 1))
    return segments, round(perimeter, 4), round(area_ratio, 4)


def bounding_box(points):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    return {"min_x": round(min(xs), 3), "max_x": round(max(xs), 3),
            "min_y": round(min(ys), 3), "max_y": round(max(ys), 3),
            "points": len(points)}

def main():
    for depth in (2, 3):
        print(f"Koch snowflake, depth {depth}")
        print("\n".join(render(snowflake_points(depth))))
        seg, per, area = stats(depth)
        print(f"Segments: {seg}  Perimeter: {per}  Area ratio: {area}\n")
    print("Single Koch curve, depth 4")
    curve = koch_segment((0.02, 0.75), (0.98, 0.75), 4)
    print("\n".join(render(curve, height=16, char="#", close=False)))
    print("Each iteration multiplies perimeter by 4/3; area stays finite.")

    print("Snowflake bounding box:", bounding_box(snowflake_points(3)))

if __name__ == "__main__":
    main()
