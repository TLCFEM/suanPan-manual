# reset

The `reset` command restores the trial state to the last committed state and/or clears diagnostic counters.

## Syntax

```text title="reset"
reset
reset (1) [(2)...]
# (1) string, reset target: model, warning, warnings, error or errors
# (2) string, additional reset target
```

With no target, `reset` is equivalent to `reset model`.

`reset model` resets the current model to the last committed state.
If an integrator is attached to the model, the model state is reset through the integrator.
Otherwise, the domain is reset directly.

`reset warning` and `reset warnings` reset the stored warning count to zero.
`reset error` and `reset errors` reset the stored error count to zero.

Multiple targets can be combined in one command.
All targets are parsed before any reset is performed.
An unknown target prints an error and cancels the whole command.
