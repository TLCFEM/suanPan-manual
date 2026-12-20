# GroupUniformDisplacement

The `GroupUniformDisplacement` constraint enforces that all nodes in the given node groups share the same displacement on a given DoF.
It uses the Lagrange multiplier method and is satisfied exactly.
It is the group-aware counterpart of [`UniformDisplacement`](UniformDisplacement.md).

## Syntax

```text title="GroupUniformDisplacement"
groupuniformdisp (1) (2) (3...)
groupuniformdisplacement (1) (2) (3...)
constraint groupuniformdisp (1) (2) (3...)
constraint groupuniformdisplacement (1) (2) (3...)
# (1) int, unique constraint tag
# (2) string, dof token
# (3...) int, node group tags
```

At least one node group tag is required.
The referenced node groups are flattened into one node list and duplicate nodes are removed.
The resolved nodes must provide at least two target DoFs.
Nodes that do not provide the selected DoF contribute no target DoF.

## Theory

For the collected DoFs $$u_0,u_1,\dots,u_{N-1}$$, the constraint enforces

$$
u_i-u_0=0,\qquad i=1,\dots,N-1.
$$

The first entry in the sorted, deduplicated node list is used as the reference node.
The constraint contributes $$N-1$$ multiplier equations to the auxiliary bordered system.

## Remarks

1. Only the selected DoF is tied; other DoFs of the targeted nodes are not modified.
2. A load applied to any tied node is redistributed among the tied nodes by the constraint.
3. The constraint is not a substitute for boundary conditions.

## Example

Three parallel trusses with different axial stiffness are connected to a common loading plane.
Two node groups target the top nodes on DoF `2`; the groups overlap on node `5`, which is counted once.
A total force of $$6$$ is applied to node `4`.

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

generate nodegroup 1 4 5
generate nodegroup 2 5 6

groupuniformdisp 4 2 1 2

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
