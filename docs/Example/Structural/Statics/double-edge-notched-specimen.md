# [★★★☆☆] Double Edge Notched Specimen

The double edge notched specimen was investigated by [Nooru-Mohamed (1992)](http://resolver.tudelft.nl/uuid:a6a773f1-dacd-4598-aa6a-960dddf71117).

This example is taken from the [thesis](https://doi.org/10.5281/zenodo.3731921).
The details of the model can be seen in Section 6.3.

The model can be downloaded [here](double-edge-notched-specimen.zip).

## Model Setup

The definitions of nodes and elements can be seen in `element_f.supan` and `node_f.supan`.

To ease the work of defining boundary conditions and load, some node groups can be defined first.

In total, four edges will be used.
Here the `generatebypoint` command is used to find all relevant nodes.

```
# find all nodes on the line segment defined by (0,0) and (200,0)
generatebypoint nodegroup 1 0. 0. 200. 0.

# find all nodes on the line segment defined by (200,0) and (200,100)
generatebypoint nodegroup 2 200. 0. 200. 100.

# find all nodes on the line segment defined by (0,200) and (200,200)
generatebypoint nodegroup 3 0. 200. 200. 200.

# find all nodes on the line segment defined by (0,100) and (0,200)
generatebypoint nodegroup 4 0. 100. 0. 200.
```

The boundary conditions are explicitly assigned to the corresponding node groups.

```
# for all four edges, the drilling DoFs are constrained
grouppenaltybc 1 ur3 1 2 3 4

# constrain horizontal movement of edge 2
grouppenaltybc 2 1 2
# constrain vertical movement of edge 1
grouppenaltybc 3 2 1
```

The horizontal tension is applied as a total force of 5kN.
A [`UniformDisplacement`](../../../Library/Constraint/UniformDisplacement.md) constraint ties the horizontal DoFs of edges 1 and 4, so the force applied to one node is redistributed over both edges and they share the same horizontal displacement.
Node 6 is excluded from the constraint since it is fixed horizontally.
The vertical displacement is applied to edges 2 and 3.
Two files `h` and `v` are used to define the amplitudes.

```
# edges 1 and 4 share the same horizontal displacement, node 6 is fixed horizontally
uniformdisp 4 1 13 14 187 188 189 190 191 192 193 194 195 196 197 198 199 200 201 5 8 11 66 67 68 120 121 122 138 139 140 141 142 143 144 145 146 147 148 149 150 151 152 153 154 155 156 157 158 159 160

# horizontal tension force of 5kN
amplitude Tabular 1 h
cload 1 1 -5E3 1 13

amplitude Tabular 2 v
groupdisplacement 2 2 .1 2 3
```

If **VTK** is enabled, it is possible to record the distribution of tension damage at each converged substep.

```
hdf5recorder 1 Visualisation DT width 3 scale 0
```

Since we are not interested in the displacement, `scale` is simply set to zero.
The output files are automatically numbered with a total width of four.
The width is changed to three in this example.
The generated visualisation files can be loaded into **ParaView** as a group to generate animations.

The analysis has a duration of two seconds.
In the first second, the horizontal tension is applied; then the vertical load is applied.

```
step static 1 2
set fixed_step_size 1
set ini_step_size 2E-3

converger RelIncreDisp 1 1E-9 20 1
```

## Results

Results are shown as follows, which agree with experimental results.

![tension damage distribution](double-edge-notched-specimen-a.png)

![the first principal stress distribution](double-edge-notched-specimen-b.png)

## Element Deletion

It is possible to further define a criterion so that elements that exceed a certain value of $$d_t$$ are removed from the model.
This is an approach adopted widely to simulate crack propagation.

```
criterion MaxHistory 1 DT .9
```

The animation of crack development is shown as follows.

![crack development](double-edge-notched-specimen.gif)

## Performance

See a typical [profiling](double-edge-notched-specimen.html).
