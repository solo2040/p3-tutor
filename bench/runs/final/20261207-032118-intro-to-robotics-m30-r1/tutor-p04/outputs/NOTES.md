# Notes

## What the learner already knows

- Comfortable with 2D vectors, basic matrix multiplication, trigonometry, and writing simple Python scripts.
- Recently completed the unit on 2D coordinate frames, rotation matrices, and 3x3 homogeneous transformation matrices (O1).
- Can apply a rotation and translation to a 2D point, understands why homogeneous coordinates bundle rotation and translation into one matrix multiply, and recognizes that pure rotations preserve vector length.

## What they do not know yet

- Planar 2-link (2R) forward kinematics, relative joint angles, and how to find a manipulator's reachable workspace (O2).
- Inverse kinematics, multiple joint solutions (such as elbow-up vs. elbow-down), and kinematic singularities (O3).
- Closed-loop PID joint control and how proportional, integral, and derivative gains affect tracking error and stability (O4).

## Curiosity beyond the mission

- Asked for the full Euler-Lagrange derivation (Coriolis/centrifugal matrix C(q, q_dot)) for a 6-DOF spatial arm. This is manipulator dynamics, beyond O1-O4 and the learner's current 2D kinematics level. Offered a lesson; build up from the 1-DOF and 2R cases.

## Where they tend to get stuck

- **Transform order:** Occasionally treats rigid-body rotation and translation as commutative when composing multiple frames.
- **Matrix inverses:** Remembers that a pure rotation matrix inverts via its transpose (`R^T`), but tends to overgeneralize that rule to full homogeneous transformation matrices or forgets to multiply the negated translation by `R^T`.
