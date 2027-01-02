# EB31OS

Elastic 3D Beam With Open Section

* Number of Nodes: 2
* Number of DoFs per node: 7 (Translation, Translation, Translation, Rotation, Rotation, Rotation, Warping)
* DoF Label: U1, U2, U3, UR1, UR2, UR3, WARP
* Does Not Support Mass
* Does Not Support Body Force

## Theory

`EB31OS` uses a constant local elastic stiffness with no section objects or integration points.
The nine local deformations follow the [B31OS](B31OS.md) order.
For initial length $$L$$, the axial stiffness is $$EA/L$$.
Each bending block has diagonal entries $$4EI/L$$ and off-diagonal entries $$2EI/L$$ with the corresponding local second moment of area.

For $$[\phi_i,\phi_j,\phi'_i,\phi'_j]$$, the torsion and warping block is

$$
\mathbf K_t=\begin{bmatrix}
a&-a&b&b\\
-a&a&-b&-b\\
b&-b&c&d\\
b&-b&d&c
\end{bmatrix},
\qquad
\begin{aligned}
a&=12EI_w/L^3+6GJ/(5L),\\
b&=6EI_w/L^2+GJ/10,\\
c&=4EI_w/L+2GJL/15,\\
d&=2EI_w/L-GJL/30.
\end{aligned}
$$

## Syntax

```text title="EB31OS"
element EB31OS (1) (2) (3) (4) (5) (6) (7) (8) (9) (10) (11) [12]
# (1) int, unique element tag
# (2) int, node i
# (3) int, node j
# (4) double, elastic modulus, E
# (5) double, shear modulus, G
# (6) double, area, A
# (7) double, local z-axis second moment of area, I_z
# (8) double, local y-axis second moment of area, I_y
# (9) double, torsional constant, J
# (10) double, warping constant, I_w
# (11) int, orientation tag
# [12] bool, nonlinear geometry switch, default: false
```

## Orientation and recording

Use [B3DOSL](Orientation.md) with the default switch for constant global stiffness.
For corotational analysis, use `B3DOSC` and set argument `[12]` to `true`.
The element then transforms the local stiffness at each update and computes the geometric stiffness from the local forces.
Initialisation rejects a mismatched orientation or switch.

`BEAME` records the nine local deformations and `BEAMS` records the corresponding local forces in the same order.
The force vector contains the axial force, two end moments about $$z$$, two about $$y$$, two end torques and two forces conjugate to the end twist rates.

```text
orientation B3DOSC 1 0 0 1
element EB31OS 2 1 2 200 80 4 16 4 20 1 1 true
recorder 3 plain Element BEAME 2
recorder 4 plain Element BEAMS 2
```
