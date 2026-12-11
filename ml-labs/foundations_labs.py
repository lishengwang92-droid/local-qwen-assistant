"""Small synthetic exercises for the foundations track. Standard library only."""
import argparse
import json
import math


def grad():
    """Quadratic objective: correct gradient need not imply stable steps."""
    def loss(w):
        return (w - 3.0) ** 2

    w, eps = 1.0, 1e-5
    traces = {}
    for eta in (0.25, 0.5, 1.0, 1.1):
        p = 0.0
        steps = [p]
        for _ in range(4):
            p -= 2 * eta * (p - 3)
            steps.append(round(p, 6))
        traces[str(eta)] = steps
    return {"analytic": 2 * (w - 3), "finite_difference": (loss(w+eps)-loss(w-eps))/(2*eps),
            "parameters": traces}


def relu():
    """Compare hand-constructed XOR neurons with a linear-only ablation."""
    cases = []
    for x in (0, 1):
        for y in (0, 1):
            hidden = [max(0, x-y), max(0, y-x)]
            cases.append({"input": [x, y], "hidden": hidden, "output": sum(hidden),
                          "without_relu": (x-y)+(y-x), "expected": x ^ y})
    return cases


def horizontal_response(image, pad=0):
    """Perform horizontal cross-correlation with kernel [-1, 1]."""
    if not image or not image[0] or any(len(row) != len(image[0]) for row in image):
        raise ValueError("Image must be nonempty and rectangular")
    if not isinstance(pad, int) or pad < 0:
        raise ValueError("Padding must be a nonnegative integer")
    out = []
    for row in image:
        line = [0]*pad + list(row) + [0]*pad
        if len(line) < 2:
            raise ValueError("Input must fit the kernel")
        out.append([b-a for a, b in zip(line, line[1:])])
    return out


def patch():
    image = [[0, 0, 4] for _ in range(3)]
    return {"valid": horizontal_response(image), "padded": horizontal_response(image, pad=1),
            "reflected": horizontal_response([row[::-1] for row in image])}


def weighted_value(scores, values, allowed):
    """Stable masked softmax for finite, scalar inputs."""
    if not scores or not len(scores) == len(values) == len(allowed):
        raise ValueError("Score, value, and mask lengths must agree and be nonempty")
    if not all(math.isfinite(x) for x in [*scores, *values]):
        raise ValueError("Inputs must be finite")
    live_scores = [s for s, keep in zip(scores, allowed) if keep]
    if not live_scores:
        raise ValueError("All positions are masked")
    top = max(live_scores)
    terms = [math.exp(s-top) if keep else 0.0 for s, keep in zip(scores, allowed)]
    total = math.fsum(terms)
    weights = [t/total for t in terms]
    return {"weights": weights, "output": math.fsum(w*v for w, v in zip(weights, values))}


def attention():
    return {"unmasked": weighted_value([2, 0], [8, 2], [True, True]),
            "shifted": weighted_value([1002, 1000], [8, 2], [True, True]),
            "masked": weighted_value([2, 0], [8, 2], [False, True])}


def ranking_scores(candidates, ranking, relevant, k):
    """Precision counts displayed slots; recall uses all relevant items, not just candidates."""
    pool = set(candidates)
    truth = set(relevant)
    if k <= 0 or not truth or len(set(ranking)) != len(ranking) or not set(ranking) <= pool:
        raise ValueError("Need a positive k, truth set, and a unique ranking within candidates")
    displayed = ranking[:k]
    hits = sum(item in truth for item in displayed)
    first = next((i for i, item in enumerate(displayed, 1) if item in truth), None)
    return {"candidate_recall": len(pool & truth)/len(truth),
            "precision": hits/len(displayed) if displayed else None,
            "recall": hits/len(truth), "reciprocal_rank": 1/first if first else 0.0,
            "requested_k": k, "displayed_slots": len(displayed)}


def rank():
    return {"narrow": ranking_scores("ABC", "BAC", "BE", 2),
            "wide": ranking_scores("ABCE", "ABEC", "BE", 3)}


LABS = {f.__name__: f for f in (grad, relu, patch, attention, rank)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lab", choices=["all", *LABS], default="all", nargs="?")
    name = parser.parse_args().lab
    print(json.dumps({n: f() for n, f in LABS.items()} if name == "all" else LABS[name](), indent=2))


if __name__ == "__main__":
    main()
