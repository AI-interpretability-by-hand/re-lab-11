"""11 · Directional ablation and weight orthogonalization"""
import json
import math


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def unit(v):
    length = math.sqrt(dot(v, v))
    if length <= 1e-12:
        raise ValueError("A direction needs nonzero length")
    return [x/length for x in v]


def erase(v, r):
    """Subtract the orthogonal projection along unit vector r."""
    return add(v, r, -dot(v, r))


def lab11(rng):
    """Compare two projections of an affine write, including its bias."""
    r, b = unit([1, 1]), [0, 1]
    def write(h):
        x, y = h
        return [2*x+y, y]
    z = [1, 2]
    correct = erase(add(write(z), b), r)
    unedited_bias = add(erase(write(z), r), b)
    hook = edit = erase([2, -1], r)
    for _ in range(3):
        hook = erase(add(hook, add(write(map(math.tanh, hook)), b)), r)
        # TODO bias · See README.md for the exercise.
        edit = add(edit, add(erase(write(map(math.tanh, edit)), r), todo("bias")))
    return dict(projected=correct, unedited_bias=unedited_bias,
                hook=hook, edit=edit, discrepancy=math.dist(hook, edit))


if __name__ == "__main__":
    result = lab11(None)
    print(json.dumps(result, indent=2, allow_nan=False))
