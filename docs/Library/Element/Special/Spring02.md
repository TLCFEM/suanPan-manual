# Spring02

Spring Using Strain

* Number of DoFs: 2
* DoF Label: U1, U2
* Does Not Support Body Force

## Background

`Spring02` is the strain-based counterpart of [`Spring01`](Spring01.md).
With $$\mathbf d=\mathbf x_j-\mathbf x_i$$ and initial separation $$L=\lVert\mathbf d\rVert$$, the scaled direction factor is set to $$\mathbf b=\mathbf d/L^2$$ when $$L>10^{-10}$, so that

$$
\epsilon=\mathbf b\cdot(\mathbf u_j-\mathbf u_i)
=\dfrac{\mathbf d\cdot(\mathbf u_j-\mathbf u_i)}{L^2}=\dfrac{\Delta}{L}
$$

is the axial strain.
The material receives $$\epsilon$$ and returns a stress $$\sigma$$ and tangent stiffness $$k$$.
The assembled stiffness and internal force are

$$
\mathbf K_e=\dfrac{k}{L^2}\mathbf c\,\mathbf c^{\mathrm T},
\qquad
\mathbf R_j=\dfrac{\sigma}{L}\mathbf c,\qquad \mathbf R_i=-\mathbf R_j,
$$

where $$\mathbf c=\mathbf d/L$$ is the initial unit direction.
The derivation of the rank-one projection and the remarks on fixed geometry are given on the [`Spring01`](Spring01.md) page.

!!! info "deviation from theory"
    If the initial separation is at or below $$10^{-10}$$, the normalization is skipped and $$\mathbf b=\mathbf d$$ is used unchanged.
    The resulting input is then not a strain and has no physical meaning; for exactly coincident nodes $$\mathbf d=0$$, so the element has no stiffness or force.

!!! note "developer note"
    The length check is only `length > 1E-10`; the source does not replace a short length by $$L=1$$.

## Syntax

```text title="Spring02"
element Spring02 (1) (2) (3) (4)
# (1) int, unique tag
# (2) int, node i
# (3) int, node j
# (4) int, material tag
```

## Remarks

The `Spring02` uses strain as the input quantity and computes stress.

1. The material must use a stress--strain law, since the element divides the relative displacement by the initial length when $$L>10^{-10}$$.
2. The initial length and axis are fixed at initialisation and are not updated.
3. For a law formulated in displacement and force, use [`Spring01`](Spring01.md) instead.
4. The element assembles neither mass nor body force.

Note only infinitesimal strain/deformation formulation is supported.
If finite deformation, such as rigid body dynamics, is involved, analysts shall use `T2D2` and `T2D2S` elements.
