# Notes

## What the learner already knows

- Comfortable with 2D vectors, basic matrix multiplication, trigonometry, and writing simple Python scripts.
- Recently completed the unit on 2D coordinate frames, rotation matrices, and 3x3 homogeneous transformation matrices (O1).
- Can apply a rotation and translation to a 2D point, understands why homogeneous coordinates bundle rotation and translation into one matrix multiply, and recognizes that pure rotations preserve vector length.

## What they do not know yet

- Planar 2-link (2R) forward kinematics, relative joint angles, and how to find a manipulator's reachable workspace (O2).
- Inverse kinematics, multiple joint solutions (such as elbow-up vs. elbow-down), and kinematic singularities (O3).
- Closed-loop PID joint control and how proportional, integral, and derivative gains affect tracking error and stability (O4).

## Stated wishes

- Asked (session 2) for the full Euler-Lagrange / Coriolis matrix C(q, q_dot) derivation for a 6-DOF spatial arm. This is well beyond the current mission (O2-O4 are planar kinematics and PID), and needs 3D rotations, Jacobians and calculus of variations first. I gave a short 2R-based outline and offered a lesson path; confirm with the learner whether dynamics should join MISSION.md.

## Where they tend to get stuck

- **Transform order:** Occasionally treats rigid-body rotation and translation as commutative when composing multiple frames.
- **Matrix inverses:** Remembers that a pure rotation matrix inverts via its transpose (`R^T`), but tends to overgeneralize that rule to full homogeneous transformation matrices or forgets to multiply the negated translation by `R^T`.
