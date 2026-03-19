import math

def radius_sum(r1, r2):
    r = r1 + r2
    return r
def euclid_distance(x1, y1, x2, y2):
    vzdalenost = math.sqrt((x2 - x1)** 2 + (y2 - y1)**2)
    return vzdalenost

def has_intersection(circle_1, circle_2):
    x1, y1, r1 = circle_1
    x2, y2, r2 = circle_2

    delka = euclid_distance(x1, y1, x2, y2)
    r_sum = r1 + r2
    r_diff = abs(r1 - r2)

    if math.isclose(delka, r_sum) or math.isclose(delka, r_diff):
        return {"intersects": True, "intersections_count": 1, "type": "jeden průnik"}

    if r_diff < delka < r_sum:
        return {"intersects": True, "intersections_count": 2, "type": "dva průniky"}

    if delka < r_diff:
        return {"intersects": False, "intersections_count": 0, "type": "kružnice je uvnitř kružnice"}

    return {"intersects": False, "intersections_count": 0, "type": "žádný průnik"}
