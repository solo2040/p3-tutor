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

- **Transform order:** Occasionally treats rigid-body rotation and translation as commutative when composing multiple frames.
- **Joint angle convention (O2):** Assumed theta2 is measured from the fixed base x-axis, giving x = L1*cos(theta1) + L2*cos(theta2). That is only right for an absolute link angle; with the usual relative joint angle it is L2*cos(theta1+theta2). Corrected in chat; check with a retrieval question next time.
- **Matrix inverses:** Remembers that a pure rotation matrix inverts via its transpose (`R^T`), but tends to overgeneralize that rule to full homogeneous transformation matrices or forgets to multiply the negated translation by `R^T`.
