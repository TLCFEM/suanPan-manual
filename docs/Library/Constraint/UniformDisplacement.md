# UniformDisplacement

The `UniformDisplacement` constraint enforces that all targeted nodes share the same displacement on a given DoF.
It uses the Lagrange multiplier method and is satisfied exactly.
It is equivalent to a set of pairwise [`MPC`](MPC.md) constraints that tie every node to the first node, but is defined as one object.

## Syntax

```text title="UniformDisplacement"
uniformdisp (1) (2) [(3) (4)...]
uniformdisplacement (1) (2) [(3) (4)...]
constraint uniformdisp (1) (2) [(3) (4)...]
constraint uniformdisplacement (1) (2) [(3) (4)...]
# (1) int, unique constraint tag
# (2) string, dof token
# (3) int, node tag
# (4) int, additional node tag
```

At least two nodes are required.
All targeted nodes must have the specified DoF.

The group variant collects the nodes from the given node groups instead of listing them directly.

```text title="GroupUniformDisplacement"
groupuniformdisp (1) (2) (3) [(4)...]
groupuniformdisplacement (1) (2) (3) [(4)...]
constraint groupuniformdisp (1) (2) (3) [(4)...]
constraint groupuniformdisplacement (1) (2) (3) [(4)...]
# (1) int, unique constraint tag
# (2) string, dof token
# (3) int, node group tag
# (4) int, additional node group tag
```

At least one group is required.
Nodes that appear in more than one group are collected once.

## Theory

For the collected DoFs $$u_0,u_1,\dots,u_{N-1}$$, the constraint enforces

$$
u_i-u_0=0,\qquad i=1,\dots,N-1.
$$

The first node in the input list is used as the reference node.
For the group variant, the collected node tags are sorted, so the smallest tag is the reference node.
The constraint contributes $$N-1$$ multiplier equations to the auxiliary bordered system.

## Remarks

1. Only the selected DoF is tied; other DoFs of the targeted nodes are not modified.
2. A load applied to any tied node is redistributed among the tied nodes by the constraint.
3. The constraint is not a substitute for boundary conditions.

## Example

Three parallel trusses with different axial stiffness are connected to a common loading plane.
The top nodes are tied on DoF `2` and a total force of $$6$$ is applied to one of them.

```text
node 1 0 0
node 2 1 0
node 3 2 0
node 4 0 1
node 5 1 1
node 6 2 1

material Elastic1D 1 100

element T2D2 1 1 4 1 1
element T2D2 2 2 5 1 2
element T2D2 3 3 6 1 3

fix 1 1 1 2 3
fix 2 2 1 2 3
fix 3 1 4 5 6

uniformdisp 4 2 4 5 6

cload 1 0 6 2 4

step static 1 1
solver Newton 1
set fixed_step_size true
set ini_step_size 1

converger RelIncreDisp 1 1E-12 10 1

analyze
exit
```

The top nodes share the vertical displacement $$u=0.01$$.
The reactions are $$1$$, $$2$$ and $$3$$, which sum to the applied force $$6$$.
