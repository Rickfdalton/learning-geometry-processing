import numpy as np
import polyscope as ps

# -------------------------------------------------
# Random camera position
# -------------------------------------------------
camera_pos = np.array([[0.0, 0.0, 0.0]])

# -------------------------------------------------
# Random skewed direction (front)
# -------------------------------------------------
np.random.seed(7)  # remove for different result each run
front = np.random.randn(3)
front = front / np.linalg.norm(front)

# -------------------------------------------------
# Random up guess (not necessarily orthogonal)
# -------------------------------------------------
up_guess = np.random.randn(3)

# -------------------------------------------------
# Build an orthonormal camera frame
# (OpenGL-style)
# -------------------------------------------------
right = np.cross(front, up_guess)
right = right / np.linalg.norm(right)

up = np.cross(right, front)
up = up / np.linalg.norm(up)

# Reshape for Polyscope (1 vector per point)
front = front.reshape(1, 3)
up    = up.reshape(1, 3)
right = right.reshape(1, 3)

# -------------------------------------------------
# Polyscope visualization
# -------------------------------------------------
ps.init()
ps.set_up_dir("y_up")

pc = ps.register_point_cloud("Camera", camera_pos)
pc.set_radius(0.03)

pc.add_vector_quantity(
    "Front",
    front,
    color=(1.0, 0.0, 0.0),
    length=1.0,
    enabled=True
)

pc.add_vector_quantity(
    "Up",
    up,
    color=(0.0, 1.0, 0.0),
    length=1.0,
    enabled=True
)

pc.add_vector_quantity(
    "Right",
    right,
    color=(0.0, 0.0, 1.0),
    length=1.0,
    enabled=True
)

ps.show()
