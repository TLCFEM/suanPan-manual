# SphericalParticle3D

Spherical DEM Particle in 3D

A discrete-element particle that attaches a sphere of given radius to a single node and carries the properties used by pairwise particle interactions: elastic modulus, Poisson ratio and damping, together with its mass.
The element defines no stiffness of its own; it contributes a constant diagonal mass matrix and exposes its parameters to the DEM contact constraints.

* Number of Nodes: 1
* Number of DoFs: 3 (Translation, Translation, Translation), or 6 if inertia is supplied
* DoF Label: U1, U2, U3, optionally UR1, UR2, UR3
* Element Type: DEM
* Constant Mass Matrix, No Stiffness
* Does Not Support Body Force

## Background

`SphericalParticle3D` is the spatial counterpart of [`SphericalParticle2D`](SphericalParticle2D.md).
It attaches a sphere of radius $$R$$ to one node and carries the elastic modulus, Poisson ratio, damping and mass used by the pairwise DEM contact law.
The element has no stiffness of its own and contributes $$\mathrm{diag}(m,m,m)$$ or $$\mathrm{diag}(m,m,m,I,I,I)$$ if inertia is supplied.

For a pair with centre distance $$d$$ and overlap $$\delta=R_i+R_j-d$$, a contact exists only for $$\delta>0$$.
With $$\hat{\mathbf r}_{ij}=(\mathbf x_i-\mathbf x_j)/d$$ directed from $$j$$ to $$i$$, relative normal velocity $$v_n=(\mathbf v_i-\mathbf v_j)\cdot\hat{\mathbf r}_{ij}$$ and pair properties $$E^*$$, $$R^*$$, $$\eta^*$$ defined on the [`SphericalParticle2D`](SphericalParticle2D.md) page, the scalar force is

$$
F_n=c_n\,v_n-k_n\,\delta,\qquad
k_n=\dfrac43 E^*\sqrt{R^*\,\delta},\qquad
c_n=k_n\,\eta^* .
$$

The pair contributes $$F_n\hat{\mathbf r}_{ij}$$ to particle $$i$$ and $$-F_n\hat{\mathbf r}_{ij}$$ to particle $$j$, and the interaction returns without contribution when $$\delta\le0$$ or $$F_n>0$$.
For implicit integration with `full=true`, the consistent tangent supplies stiffness and damping matrix contributions; explicit integration skips them.
The same source sign convention applies: at zero relative velocity a compressed pair gives $$F_n<0$$, which points opposite to the conventional repulsive Hertz direction.
Contact is normal only; no tangential spring or friction law is implemented in the current interaction.

!!! warning "implementation limitation"
    Only the normal Hertzian law is available.
    The DEM constraint uses translational velocities only, so the optional rotational inertia does not enter the contact force.

## Syntax

```text title="SphericalParticle3D"
element SphericalParticle3D (1) (2) (3) (4) (5) (6) (7) [8]
# (1) int, unique element tag
# (2) int, node tag
# (3) double, particle radius
# (4) double, elastic modulus
# (5) double, Poisson ratio
# (6) double, damping
# (7) double, mass
# [8] double, optional rotational inertia
```

## Remarks

1. With five parameters `(3)...(7)`, the element is `SphericalParticle3D`: it has DoFs U1, U2 and U3 and a mass matrix $$\mathrm{diag}(m,m,m)$$.
2. If the inertia `(8)` is given, `InertialSphericalParticle3D` is created instead: the rotational DoFs UR1, UR2 and UR3 are added and the mass matrix becomes $$\mathrm{diag}(m,m,m,I,I,I)$$.
3. The radius, damping, elastic modulus and Poisson ratio are read by DEM interactions to build the effective radius, damping and modulus of a particle pair, so use a unit system consistent with the rest of the model.
4. Use this element together with an [interaction](../../../Collection/Define/interaction.md) and a `MolecularDynamics3D` constraint, as in the `Other/MD3D` example.
5. The cell size used for neighbour search is twice the largest particle radius, so a particle moving more than that distance in one step triggers a speed warning.
6. Use a `full`, `sparse` or `sparse symmetric` storage scheme so that the contact stiffness and damping can be assembled.
7. See [`SphericalParticle2D`](SphericalParticle2D.md) for the derivation of the Hertzian law and for the reference list.

## Example

```text
element SphericalParticle3D 1 1 1. 1e3 .2 1e-4 1.
```
