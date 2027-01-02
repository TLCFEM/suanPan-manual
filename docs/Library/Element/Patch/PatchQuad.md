# PatchQuad

Patch of Quadrilateral Elements

* Number of DoFs: 2
* DoF Label: U1, U2
* Number of Nodes: varies
* Supports Mass
* Supports Body Force

## Background

`PatchQuad` is the two-dimensional membrane patch element of the isogeometric framework described in [Patch](Patch.md).
It builds a NURBS surface from two knot vectors and a rectangular grid of control nodes, each carrying two translational DoFs.
The third coordinate of each control node is interpreted as the NURBS weight.
The displacement field is $$\mathbf u=\sum_{ij}R_{ij}\mathbf u_{ij}$$, and the in-plane strain follows from the physical derivatives of the tensor-product basis.
The number of Gauss points per axis is the maximum of two and one plus the highest polynomial degree of the two knot vectors, and the same tensor-product rule is used on every knot span for the stiffness, consistent mass and body force.
Each stiffness, mass and body-force contribution is multiplied by the thickness.

## Syntax

A key-value style is used.

```text title="PatchQuad"
element PatchQuad (1) -node (2...) -knotx (3...) -knoty (4...) -material (5) [-thickness (6)]
# (1) int, unique element (patch) tag
# (2...) int, node tags of control node polygon
# (3...) double, knot vector along x axis
# (4...) double, knot vector along y axis
# (5) int, material tag
# (6) double, thickness
```

## Remarks

The keys `-node`, `-knotx`, `-knoty` and `-material` are required, while `-thickness` is optional.
The number of control nodes must equal the product of the numbers of basis functions implied by the two knot vectors, and the nodes are ordered lexicographically.
The third coordinate of each control node is the NURBS weight, so use one for an ordinary B-spline surface.
For a plane-strain material the implementation overrides the thickness with one, so the supplied value is ignored.
A 2D material tag is required, and a consistent mass is assembled when the material supplies a density.
For the three-dimensional counterpart see [PatchCube](PatchCube.md).

## References

1. [10.1016/j.cma.2004.10.008](https://doi.org/10.1016/j.cma.2004.10.008)
