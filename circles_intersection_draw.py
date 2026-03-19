import matplotlib.pyplot as plt

def draw_data(circle_1, circle_2):

    def unpack(c):
        if isinstance(c, dict):
            return c["x"], c["y"], c["r"]
        return c

    x1, y1, r1 = unpack(circle_1)
    x2, y2, r2 = unpack(circle_2)

    fig, ax = plt.subplots()

    c1 = plt.Circle((x1, y1), r1, fill=False, color="blue", linewidth=2)
    c2 = plt.Circle((x2, y2), r2, fill=False, color="red", linewidth=2)

    ax.add_patch(c1)
    ax.add_patch(c2)

    all_x = [x1 - r1, x1 + r1, x2 - r2, x2 + r2]
    all_y = [y1 - r1, y1 + r1, y2 - r2, y2 + r2]

    ax.set_xlim(min(all_x) - 1, max(all_x) + 1)
    ax.set_ylim(min(all_y) - 1, max(all_y) + 1)

    ax.set_aspect("equal")

    plt.grid(True)
    plt.show()


