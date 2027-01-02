# TranslationConnector

Translation Connector Implemented via Penalty Method

* Does Not Support Body Force

## Syntax

### TranslationConnector2D

* Number of Nodes: 3
* Number of DoFs: 2 (Translation: UX, Translation: UY)

```text title="TranslationConnector"
element TranslationConnector2D (1) (2) (3) (4) (5)
# (1) int, unique element tag
# (2) int, node i
# (3) int, node j
# (4) int, node k
# (5) double, penalty factor
```

### TranslationConnector3D

* Number of Nodes: 3
* Number of DoFs: 3 (Translation: UX, Translation: UY, Translation: UZ)

```text
element TranslationConnector3D (1) (2) (3) (4) (5)
# (1) int, unique element tag
# (2) int, node i
# (3) int, node j
# (4) int, node k
# (5) double, penalty factor
```

## Theory

The schematic is shown as follows.

![TranslationConnector](TranslationConnector.svg)

The initial position of node $$k$$ is not necessarily on the line defined by nodes $$i$$ and $$j$$.

The `TranslationConnector` will pull node $$k$$ to the (closest point of) line defined by nodes $$i$$ and $$j$$.

The ratio

$$
c=\dfrac{(\mathbf X_k-\mathbf X_i)\cdot(\mathbf X_j-\mathbf X_i)}
{(\mathbf X_j-\mathbf X_i)\cdot(\mathbf X_j-\mathbf X_i)}
$$

is computed from the initial positions and remains constant during the analysis.
With the fixed ratio $$c$$, the residual uses the current nodal positions $$\mathbf x_a=\mathbf X_a+\mathbf u_a$$:

$$
\mathbf d_k=\alpha\big[(1-c)\mathbf x_i+c\,\mathbf x_j-\mathbf x_k\big],
\qquad
\mathbf R_k=\mathbf d_k,\qquad
\mathbf R_i=-(1-c)\mathbf d_k,\qquad
\mathbf R_j=-c\,\mathbf d_k .
$$

Equivalently, with the fixed initial projection residual $$\mathbf r_0=(1-c)\mathbf X_i+c\,\mathbf X_j-\mathbf X_k$$, the node-$$k$$ residual is

$$
\mathbf d_k=\alpha\big[\mathbf r_0+(1-c)\mathbf u_i+c\,\mathbf u_j-\mathbf u_k\big],
$$

so a node that does not initially lie on the host line carries a nonzero geometric residual unless its displacement enforces the projection.
The reactions on nodes $$i$$ and $$j$$ are $$-(1-c)\mathbf d_k$$ and $$-c\,\mathbf d_k$$, so the three nodal forces are self-equilibrated.
With $$\mathbf w=[(1-c)\mathbf I,\ c\mathbf I,\ -\mathbf I]$$, the tangent is

$$
\mathbf K=-\alpha\,\mathbf w^{\mathrm T}\mathbf w,
$$

which is symmetric, negative semidefinite and of rank equal to the number of translational DoFs.
It is assembled once at initialization and kept constant.

!!! warning "implementation limitation"
    The ratio $$c$$ is frozen at initialization.
    A standard node-to-line constraint re-projects the node at every step, whereas this element keeps the initial parametric position even when the line rotates and retains the initial projection offset in its residual.

## Remarks

1. The penalty factor `[5]` is taken as an absolute value, so a negative input produces the same constraint stiffness.
2. The ratio $$c$$ is frozen at the initial configuration, making this a linear constraint that does not follow large rigid rotations of the host line.
3. Unlike [`Tie`](Tie.md), the constraint is geometric: node $$k$$ is attached to the closest point of the line through nodes $$i$$ and $$j$$, not to an arbitrary algebraic combination of DoFs.
4. Choose a penalty large relative to the connected stiffness but small enough to preserve conditioning, as discussed on the [`Tie`](Tie.md) page.
5. The element assembles neither mass nor body force.
