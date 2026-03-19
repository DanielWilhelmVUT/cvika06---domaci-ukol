import matplotlib.pyplot as plt

def load_signal_from_txt(path):
    values = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                values.append(float(line))
        return values

def plot_signal(values):
    plt.plot(values)
    plt.title("Signal")
    plt.xlabel("Index")
    plt.ylabel("Hodnota")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    path = "ekg_signal.txt"

    values = load_signal_from_txt(path)