# Quiz 0001: transform order and homogeneous inverses still open

On quiz 0001 the learner computed a rotate-then-translate result, explained why homogeneous coordinates are used, and applied length preservation under rotation correctly. They chose "order does not matter" (M1) for composing a rotation and a translation. They also inverted a full homogeneous matrix as R^T with translation -p, and justified a transpose inverse for any homogeneous matrix (M2).

**Evidence:** quiz 0001, submission s1, items q1, q5, q6 (open errors) and q2, q3, q4 (correct).
**Implications:** Before relying on composition in O2 (2R forward kinematics), revisit transform order and derive T^-1 = [R^T, -R^T p]. Open misconceptions: M1, M2.
