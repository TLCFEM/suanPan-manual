# Mindlin

Mindlin Plate Element

* Number of Nodes: 4
* Number of DoFs: 3 (Translation, Rotation, Rotation)
* DoF Label: U3, UR1, UR2
* Supports Body Force
* Constant Consistent Mass Matrix With 2×2 Gauss Integration

![encoding](../PIC/Q4.svg)

## Background

The Mindlin--Reissner plate theory relaxes the Kirchhoff condition by treating the section rotation $$\mathbf\theta$$ as an independent field.

The transverse displacement $$w$$ and the two rotations have independent interpolations, and the transverse shear strain is the difference between the slope of $$w$$ and the section rotation, $$\mathbf\gamma=\nabla w-\mathbf\theta$$ up to the sign convention used for the two rotation components.

!!! info "deviation from theory"
    The source assembles $$\gamma_1=\partial w/\partial y-\theta_1$$ and $$\gamma_2=\partial w/\partial x+\theta_2$$, so the shear components are swapped and signed differently from texts that write $$\mathbf\gamma=\nabla w-\mathbf\theta$$ with the same ordering.
    The rotation DoFs are local plate rotations and are not the global vector components implied by that compact notation.

The curvature is $$\mathbf\kappa=\nabla\mathbf\theta$$ in the symmetric part, and the strain at a fibre of coordinate $$z$$ is $$\mathbf\varepsilon(z)=\mathbf\kappa^{\rm sym}\,z$$, while the shear strain is uniform through the thickness.

The internal energy therefore contains a bending part of order $$t^3$$ and a shear part of order $$t$$.

As the thickness tends to zero, the shear energy enforces $$\mathbf\gamma\approx 0$$ pointwise, and a displacement element that interpolates $$w$$ and $$\mathbf\theta$$ with the same order becomes over-constrained and locks, giving a response that is far too stiff.

The implementation avoids this shear locking by using the MITC4 covariant transverse shear interpolation from the edge midpoints, evaluated with $$2\times2$$ Gauss points and scaled by $$5/6$$.

The shear stiffness is assembled as

$$
\mathbf K_s=\dfrac{5}{6}\,G\,t\,\mathbf K_{\mathrm{MITC4}},
$$

where $$G$$ is the shear modulus supplied by the material and $$\mathbf K_{\mathrm{MITC4}}$$ is the MITC4 transverse shear stiffness obtained from edge-midpoint covariant shear interpolation integrated with $$2\times2$$ Gauss points.

This assumed-shear interpolation is of the type analysed by Malkus and Hughes.

!!! info "deviation from theory"
    The transverse shear strain is interpolated from edge midpoints rather than evaluated directly from the bilinear rotations and deflection, and the shear stiffness carries a fixed factor of $$5/6$$.
    No separate shear correction factor is computed from the section shape, so $$5/6$$ is fixed in the implementation.

The bending part is integrated with 2-by-2 Gauss points in the plane and with the chosen number of Gauss layers through the thickness.
The consistent mass matrix uses the same 2-by-2 in-plane rule and contains the translational mass $$\rho t$$ and the rotary inertia $$\rho t^3/12$$ about the two in-plane axes; the body force uses the same 2-by-2 in-plane rule and acts only on the transverse displacement $$U_3$$.

## Syntax

```text title="Mindlin"
element Mindlin (1) (2...5) (6) (7) [8]
# (1) int, unique element tag
# (2...5) int, node i, j, k, l
# (6) int, material tag
# (7) double, thickness
# [8] int, number of integration points, default: 5
```

## Remarks

* A zero shear modulus reported by the material causes initialization to fail, since the MITC4 transverse shear stiffness cannot be formed.

!!! warning "implementation limitation"
    The element is restricted to four-node quadrilaterals and requires a material that reports a nonzero shear modulus.
    The through-thickness integration is the only adjustable rule.

!!! note "developer note"
    The MITC4 shear stiffness with its fixed $$5/6$$ factor is hard-coded.

* The thickness is required and scales both the shear penalty and the through-thickness fibre coordinates.
* The optional argument selects the through-thickness Gauss rule and defaults to five points, while the in-plane rule for bending is a fixed 2-by-2 Gauss rule.
* The shear term uses assumed covariant shear interpolation, while the bending part is integrated with the fixed 2-by-2 in-plane rule and the selected through-thickness rule.
* Use a plane-stress two-dimensional material such as [`Elastic2D`](../../Material/Material2D/Elastic2D.md) so that the integrated bending stiffness has the correct $$Et^3/[12(1-\nu^2)]$$ coefficient.
* This is a plate-only element with three DoFs per node; for a six-DoF flat shell use [S4](../Shell/S4.md), which combines it with the [GQ12](../Membrane/Drilling/GQ12.md) membrane.
* For thin plates where transverse shear is negligible, [DKT4](DKT4.md) gives a locking-free Kirchhoff alternative.

## References

1. Influence of rotary inertia and shear on flexural motions of isotropic elastic plates
2. The effect of transverse shear deformation on the bending of elastic plates
3. [10.1016/0045-7825(78)90005-1](https://doi.org/10.1016/0045-7825(78)90005-1)
4. [ISBN 978-0-486-41181-1](https://search.worldcat.org/search?q=bn:9780486411811)
