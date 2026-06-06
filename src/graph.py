import matplotlib.pyplot as plt
import numpy as np


class Graph:
    def __init__(self):
        self.figure, self.axes = plt.subplots()
        self.axes.set_aspect("equal", "box")
        self.axes.set_xlabel("x")
        self.axes.set_ylabel("y")
        self.axes.set_xlim(0, 10)
        self.axes.set_ylim(0, 10)
        self.axes.grid(
            True,
            which="both",
            linestyle="--",
            linewidth=0.5,
            color="gray",
            alpha=0.5,
        )
        self.scatter = self.axes.scatter(
            [],
            [],
            s=50,
            c="tab:blue",
            edgecolors="white",
            linewidths=0.8,
        )
        (self.ctrl_line,) = self.axes.plot(
            [],
            [],
            color="gray",
            linestyle="--",
            linewidth=0.8,
            alpha=0.7,
        )
        self.points = np.empty((0, 2), dtype=float)
        self.selected_index = None
        self.figure.canvas.mpl_connect("button_press_event", self.on_press)
        self.figure.canvas.mpl_connect("motion_notify_event", self.on_motion)
        self.figure.canvas.mpl_connect("button_release_event", self.on_release)

    def find_index(self, x, y, tol=0.3):
        if self.points.size == 0:
            return None

        diffs = self.points - (x, y)
        dist_sq = np.sum(diffs * diffs, axis=1)
        idx = np.argmin(dist_sq)

        return idx if dist_sq[idx] <= tol * tol else None

    def show_graph(self):
        plt.show()

    def on_press(self, event):
        if event.inaxes != self.axes:
            return

        x, y = event.xdata, event.ydata
        idx = self.find_index(x, y)

        if event.button == 1:
            if idx is not None:
                self.selected_index = idx
            else:
                self.create_point(x, y)
        elif event.button == 3:
            if idx is not None:
                self.remove_point(idx)

    def on_motion(self, event):
        if self.selected_index is None or event.inaxes != self.axes:
            return

        x, y = event.xdata, event.ydata
        self.update_point(self.selected_index, x, y)

    def on_release(self, event):
        self.selected_index = None

    def create_point(self, x, y):
        new_point = np.array([[x, y]])
        self.points = np.vstack([self.points, new_point])

        if self.points.shape[0] > 0:
            xs = self.points[:, 0]
            ys = self.points[:, 1]
            self.scatter.set_offsets(np.column_stack([xs, ys]))
            self.ctrl_line.set_data(xs, ys)
        else:
            self.scatter.set_offsets([])
            self.ctrl_line.set_data([], [])

        self.figure.canvas.draw_idle()

    def remove_point(self, index):
        if 0 <= index < self.points.shape[0]:
            self.points = np.delete(self.points, index, axis=0)

            if self.points.shape[0] > 0:
                xs = self.points[:, 0]
                ys = self.points[:, 1]
                self.scatter.set_offsets(np.column_stack([xs, ys]))
                self.ctrl_line.set_data(xs, ys)
            else:
                self.scatter.set_offsets([])
                self.ctrl_line.set_data([], [])

            self.figure.canvas.draw_idle()

    def update_point(self, index, x, y):
        if 0 <= index < self.points.shape[0]:
            self.points[index] = [x, y]

            xs = self.points[:, 0]
            ys = self.points[:, 1]
            self.scatter.set_offsets(np.column_stack([xs, ys]))
            self.ctrl_line.set_data(xs, ys)

            self.figure.canvas.draw_idle()
