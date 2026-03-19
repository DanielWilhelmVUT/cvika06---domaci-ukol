from circles_stats import has_intersection
from circles_intersection_draw import draw_data

if __name__ == "__main__":

    circle_1 = {"x": 6, "y": 0, "r": 3}
    circle_2 = {"x": 0, "y": 0, "r": 3}

    c1 = (circle_1["x"], circle_1["y"], circle_1["r"])
    c2 = (circle_2["x"], circle_2["y"], circle_2["r"])

    result = has_intersection(c1, c2)

    print(f"Protínají se: {result['intersects']}")
    print(f"Počet průniků: {result['intersections_count']}")
    print(f"Typ: {result['type']}")

    draw_data(circle_1, circle_2)
