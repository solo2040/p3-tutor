# 0001 - 2D Coordinate Frames and Homogeneous Transforms

- **Objective:** O1 — Represent 2D positions and orientations using rotation matrices and homogeneous transformation matrices, and compose transforms in the correct order.
- **Duration:** 30 minutes
- **Status:** Completed (ready for quiz `0001` review and moving to O2)

## What was covered

- **2D rotation matrices:** Representing a frame's orientation with a 2x2 orthogonal matrix $R(\theta)$ and verifying that pure rotations preserve vector length and angles.
- **Homogeneous coordinates:** Extending 2D points to $[x, y, 1]^T$ and packing rotation $R$ and translation $p$ into a single 3x3 homogeneous transformation matrix $T$.
- **Composing transforms:** Multiplying homogeneous matrices to chain frame-to-frame transforms, emphasizing that matrix multiplication is non-commutative so transform order matters.
- **Inverting transforms:** Contrasting pure rotation inverses ($R^{-1} = R^T$) with full homogeneous transform inverses, where the translation block must be rotated into the new frame ($-R^T p$).

## Check-yourself takeaways

- The learner comfortably applied a 90-degree rotation and translation to a 2D point and explained why homogeneous coordinates unify rotation and translation into one multiplication.
- They still need practice checking multiplication order when chaining transforms and remembering not to use a simple transpose or unrotated $-p$ when inverting a full homogeneous matrix.

## Next step

- Review quiz `0001` feedback on transform order and homogeneous inverses, then begin **O2: Planar 2R Forward Kinematics and Reachable Workspace**.
