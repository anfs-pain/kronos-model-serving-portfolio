"""Offline synthetic model-serving example; not a predictor for real markets."""
import argparse
import json
import math
from functools import lru_cache

RESOLUTIONS = {"short": 12, "medium": 24, "long": 48}

@lru_cache(maxsize=64)
def bars(resolution="medium", as_of=100):
    if resolution not in RESOLUTIONS:
        raise ValueError("unknown resolution")
    if type(as_of) is not int or not RESOLUTIONS[resolution] <= as_of <= 100000:
        raise ValueError("as_of must be an in-range integer")
    return tuple(round(40 + math.sin(i/5) + 0.02*i, 6)
                 for i in range(as_of - RESOLUTIONS[resolution] + 1, as_of + 1))

class SyntheticBackend:
    def score(self, sequence):
        half = len(sequence) // 2
        a = sum(sequence[:half]) / half
        b = sum(sequence[half:]) / (len(sequence)-half)
        return round((1 + math.tanh(b-a))/2, 6)

def forecast(resolution="medium", as_of=100, backend=None):
    data = bars(resolution, as_of)
    score = (backend or SyntheticBackend()).score(data)
    return {"synthetic": True, "resolution": resolution, "as_of": as_of,
            "observations": len(data), "score": score}

def composite(as_of=100):
    parts = [forecast(res, as_of) for res in ("medium", "long")]
    return {"synthetic": True, "components": parts,
            "mean_score": round(sum(p["score"] for p in parts)/len(parts), 6)}

def dispatch(operation, resolution="medium", as_of=100):
    if operation == "status":
        return {"synthetic": True, "backend": "deterministic-mock",
                "resolutions": sorted(RESOLUTIONS)}
    if operation == "bars":
        return {"synthetic": True, "as_of": as_of, "closes": bars(resolution, as_of)}
    if operation == "forecast":
        return forecast(resolution, as_of)
    if operation == "composite":
        return composite(as_of)
    raise ValueError("unknown operation")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("operation", choices=["status","bars","forecast","composite"])
    p.add_argument("--resolution", default="medium", choices=RESOLUTIONS)
    p.add_argument("--as-of", default=100, type=int)
    a = p.parse_args()
    try:
        print(json.dumps(dispatch(a.operation, a.resolution, a.as_of), indent=2))
    except ValueError as e:
        p.error(str(e))
