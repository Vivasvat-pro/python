import threading, time, tkinter as tk, warnings
import numpy as np
from PIL import Image, ImageDraw
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
DATA_FILE = "doodles_15.npz"
DOODLES_PER_KIND = 2400
NEURONS = 255
ROUNDS = 20
USE_BAD_DATA = False
warnings.filterwarnings("ignore")
data = np.load(DATA_FILE)
pictures, labels = data["pictures"], data["labels"]
kinds = sorted(set(labels))
print(f"doodle 0 ({labels[0]}) is 28 x 28 numbers")
print("\n".join("".join("#" if n > 128  else "." for n in row) for row in pictures[0]))
window = tk.Tk()
window.title("doodle guesser")
window.geometry("1280x720")
window.resizable(False, False)
def place(widget, x, y, width, height):
    widget.place(x=x, y=y, width=width, height=height)
    return widget
canvas = place(tk.Canvas(window, bg="white"), 16, 16, 864, 688)
status = place(tk.Label(window, font = ("Arial", 20), wraplengh=350, justify="left",anchor="nw"),912,16,352,364)
model,strokes,ready,busy = None, [],"",""
def animate(step=0):
    if busy:
        status.config(text=busy + "." * (step % 12 + 1))
    window.after(250, animate, step + 1)
def train():
    global model, ready, busy
    rows = (pictures.reshape(len(pictures),-1) / 255).astype(np.float32)
    print()