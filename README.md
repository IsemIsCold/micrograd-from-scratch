# micrograd from scratch

An autograd engine I'm building from my own notes. I studied the ideas from Andrej Karpathy's **micrograd** lecture (*Neural Networks: Zero to Hero*), then wrote this code myself without following or copying his.

Goal: understand backpropagation by building a tiny autograd engine on single numbers, then a small neural net on top of it.

## Progress log

### 2026-12-08 — Day 1: the `Value` object
- `Value` class that wraps a number and remembers how it was made (`_prev` = its parents, `_op` = the operation)
- `__repr__` so values print as `Value(data=...)`
- Operator overloading: `+` (`__add__`), `*` (`__mul__`), `/` (`__truediv__`), `//` (`__floordiv__`), `**` (`__pow__`)
- Numerical derivative check: nudged `a` by a tiny `h` and compared outputs, to see what a gradient means before computing it with backprop

What I learned today:
- A gradient is just a derivative: how much the output moves when you nudge one input. `a.grad` = dL/da.
- Backprop = the chain rule applied node by node, walking the graph from the output back to the inputs, reusing each node's gradient for everything below it.
- Local rules: `+` passes the gradient through unchanged; `*` gives each input the *other* input's value times the gradient.
- Why `_children` is a tuple when passed in but stored as a `set`, why internal names start with `_`, and what dunder methods are.

### Next
- [ ] Record children and op in every operation, e.g. `Value(self.data + other.data, (self, other), '+')`
- [ ] Add `grad` and a `_backward` function to each operation
- [ ] `tanh`, `__neg__`, `__sub__`; build division as `self * other**-1`
- [ ] `backward()` with a topological sort
- [ ] `nn.py`: `Neuron`, `Layer`, `MLP`, then a training loop
