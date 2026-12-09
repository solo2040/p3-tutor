# Notes

## What the learner already knows

- Comfortable with 2D vectors, basic matrix multiplication, trigonometry, and writing simple Python scripts.
- Recently completed the unit on 2D coordinate frames, rotation matrices, and 3x3 homogeneous transformation matrices (O1).
- Can apply a rotation and translation to a 2D point, understands why homogeneous coordinates bundle rotation and translation into one matrix multiply, and recognizes that pure rotations preserve vector length.

## What they do not know yet

- Planar 2-link (2R) forward kinematics, relative joint angles, and how to find a manipulator's reachable workspace (O2).
- Inverse kinematics, multiple joint solutions (such as elbow-up vs. elbow-down), and kinematic singularities (O3).
- Closed-loop PID joint control and how proportional, integral, and derivative gains affect tracking error and stability (O4).

## Where they tend to get stuck

- **Workspace shape (O2/O3):** Believed a 2R arm reaches every point in a full disc of radius L1 + L2, ignoring the inner hole of radius |L1 - L2| when the links differ. Asked about reaching the origin with L1 = 3, L2 = 1 (corrected in chat: the reachable set is the annulus 2 to 4, so the origin is out of reach). Worth revisiting as retrieval practice when teaching O2.

- **Transform order:** Occasionally treats rigid-body rotation and translation as commutative when composing multiple frames.
- **Matrix inverses:** Remembers that a pure rotation matrix inverts via its transpose (`R^T`), but tends to overgeneralize that rule to full homogeneous transformation matrices or forgets to multiply the negated translation by `R^T`.
