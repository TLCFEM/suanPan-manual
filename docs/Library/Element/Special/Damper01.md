# Damper01/Damper03

Viscous/Nonviscous Damper

* Does Not Support Body Force

This damper uses **displacement** and **velocity** as inputs, not strain and strain rate, which means element length is not used to compute strain or strain rate.

## Damper01

This `Damper01` is a simple 2D viscous/nonviscous damper.

See this [example](../../../Example/Structural/Dynamics/dynamic-analysis-of-a-portal-frame.md).

* Number of Nodes: 2
* Number of DoFs: 2 (Translation, Translation)
* DoF Label: U1, U2

## Damper03

This `Damper03` is a simple 3D viscous/nonviscous damper.

* Number of Nodes: 2
* Number of DoFs: 3 (Translation, Translation, Translation)
* DoF Label: U1, U2, U3

## Background

A viscous damper supplies a force proportional to the relative velocity of its two ends, so on its own it dissipates energy without storing it.
Let $$\mathbf c$$ be the unit vector from node $$i$$ to node $$j$$, computed once from the initial coordinates, and define $$\Delta\mathbf u=\mathbf u_j-\mathbf u_i$$ and $$\Delta\mathbf v=\mathbf v_j-\mathbf v_i$$.
The element passes the projected displacement and velocity

$$
\epsilon=\mathbf c\cdot\Delta\mathbf u,\qquad
\dot\epsilon=\mathbf c\cdot\Delta\mathbf v
$$

to the associated one-dimensional material.
The material returns a trial stress, damping coefficient and, optionally, stiffness.
The element assembles the trial resistance from the material stress, the viscous matrix from the material damping coefficient, and the stiffness matrix only when the material returns a nonempty stiffness.
The element length does not enter these expressions, so $$\epsilon$$ is a displacement rather than a strain and the material must use a displacement--force or displacement--velocity law.

!!! info "deviation from theory"
    A standard axial bar or dashpot converts the relative velocity into a strain rate by dividing by the member length.
    This element passes the raw projected velocity, so the material coefficient must be given as force per velocity rather than as a viscosity in stress per strain rate.

The assembled resistance and damping matrix are

$$
\mathbf R_j=\mathbf c\,N,\qquad \mathbf R_i=-\mathbf R_j,\qquad
\mathbf C_e=\begin{bmatrix}\mathbf c\\-\mathbf c\end{bmatrix}c_t\begin{bmatrix}\mathbf c&-\mathbf c\end{bmatrix}^{\mathrm T}.
$$

In the expressions above, $$N$$ is the material trial stress projected through $$\mathbf c$$ and $$c_t$$ is its trial damping projected in the same way; if the material also returns a tangent stiffness, the same rank-one projection forms $$\mathbf K_e$$.
The element keeps `modify_viscous` disabled.

!!! warning "implementation limitation"
    Element damping modifiers such as `LinearViscosity` and `ElementalLee` skip this element, so its damping must come from the assigned material.

!!! note "developer note"
    The constructor sets `modify_viscous` to false.

## Syntax

```text title="Damper01"
element Damper01 (1) (2) (3) (4)
element Damper03 (1) (2) (3) (4)
# (1) int, unique tag
# (2) int, node i
# (3) int, node j
# (4) int, material tag of associated (non)viscosity material
```

## Remarks

Both viscous and nonviscous materials can be used for this element, see [Viscosity](../../Material/Material1D/Viscosity/NonlinearViscosity.md).

1. The material sees the projected relative displacement and velocity, so its stiffness has units of force per length and its damping coefficient has units of force per velocity.
2. The direction $$\mathbf c$$ is fixed at initialisation from the initial node coordinates, so a large rigid rotation of the damper is not followed.
3. A material that defines only a viscous force, such as a power-law dashpot, is sufficient; a separate spring can be added with [`Spring01`](Spring01.md) or with the Maxwell model in [`Damper02`](Damper02.md).
4. `Damper05` and `Damper06` call the material with zero displacement and only the projected relative velocity, and assemble only the viscous force `trial_viscous_force` and viscous matrix `trial_viscous`.
   They do not assemble `trial_resistance` or update `trial_stiffness` in `update_status()`, even if the assigned material returns stress or stiffness; inherited initialisation can still set an initial stiffness when the material supplies one.

## Variants

`Damper05` is the revised 2D damper: `element Damper05 (1) (2) (3) (4)` takes only the two nodes and one damper material tag, and calls the material with zero displacement and the projected relative velocity alone, so the element length is not used.
`Damper06` is the 3D counterpart with the same four arguments and three translational DoFs per node.
Both inherit `Damper01` and override only `update_status()`, so they assemble `trial_viscous_force` and `trial_viscous` and leave the material resistance and stiffness contributions unset in `update_status()`.
The element assembles no mass matrix.
