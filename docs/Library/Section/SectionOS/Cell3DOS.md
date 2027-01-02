# Cell3DOS

Basic Building Block for 3D OS Section

## References

1. [Distributed plasticity analysis of steel building structural systems](https://www.proquest.com/dissertations-theses/distributed-plasticity-analysis-steel-building/docview/304696456/se-2)

## Syntax

```text title="Cell3DOS"
section Cell3DOS (1) (2) (3) (4) (5) (6) [7] [8]
# (1) int, unique section tag
# (2) double, area
# (3) double, warping function at the cell centre
# (4) double, derivative with respect to local y
# (5) double, derivative with respect to local z
# (6) int, material tag
# [7] double, local y coordinate, default: 0.0
# [8] double, local z coordinate, default: 0.0
```

## Cell coordinates and material

Each cell represents one integration point of area $$A$$ in the cross-section.
Measure $$(y,z)$$ from the beam reference axis to the cell centre in the [local frame](../../Element/Beam/Orientation.md).
Supply the signed coordinates directly.
The cell stores the opposite offsets internally and recovers the arms $$(y,z)$$ for both the initial stiffness and subsequent updates.

Evaluate $$\omega$$, $$p_y=\partial\omega/\partial y$$ and $$p_z=\partial\omega/\partial z$$ at the same point.
The shear strains use $$p_y-z$$ and $$p_z+y$$, so a cell at the origin can still contribute to torsion.

Use an OS material such as [ElasticOS](../../Material/MaterialOS/ElasticOS.md), [OS146](../../Material/Wrapper/OS146.md) for a 3D host or [OS146S](../../Material/Wrapper/OS146S.md) for a 1D host with elastic shear.
The cell contributes $$\rho A$$ to the mass per unit length, where $$\rho$$ is the material density.

See [Fibre3DOS](Fibre3DOS.md) for the strain equations and recorder outputs.

## Example

The following cell has area 2, centre $$(2,-1)$$ and warping function value 0.5.

```text
material ElasticOS 1 200 0.25
section Cell3DOS 1 2 0.5 0.25 -0.5 1 2 -1
```

See the [thin-walled section example](../../../Example/Structural/Statics/thin-walled-section.md) for mesh-based cell generation.
