# Notes

## What the learner already knows

- Comfortable with 2D vectors, basic matrix multiplication, trigonometry, and writing simple Python scripts.
- Recently completed the unit on 2D coordinate frames, rotation matrices, and 3x3 homogeneous transformation matrices (O1).
- Can apply a rotation and translation to a 2D point, understands why homogeneous coordinates bundle rotation and translation into one matrix multiply, and recognizes that pure rotations preserve vector length.

## What they do not know yet

- Planar 2-link (2R) forward kinematics, relative joint angles, and how to find a manipulator's reachable workspace (O2).
- Inverse kinematics, multiple joint solutions (such as elbow-up vs. elbow-down), and kinematic singularities (O3).
- Closed-loop PID joint control and how proportional, integral, and derivative gains affect tracking error and stability (O4).

## Working notes (tutor)

- Lesson 0001 (O2, 30 min) written: planar 2R forward kinematics and workspace. Quiz 0002 and its key are ready; cheat sheet in `cheatsheets/`. Not yet taken, so O2 is not yet shown as learned.
- The lesson relies on the learner's O1 order-of-composition skill; quiz 0001 feedback on order and inverses is still unreviewed.
- Misconceptions the lesson targets: using theta2 as a world angle, "angles add so positions add", reversed factor order, workspace as a full disc.

## Where they tend to get stuck

- **Transform order:** Occasionally treats rigid-body rotation and translation as commutative when composing multiple frames.
- **Matrix inverses:** Remembers that a pure rotation matrix inverts via its transpose (`R^T`), but tends to overgeneralize that rule to full homogeneous transformation matrices or forgets to multiply the negated translation by `R^T`.
