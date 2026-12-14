"""Independent exercises (deterministic, offline)."""
def remaining(total=1000, instructions=200, evidence=500, output=200):
    return total - instructions - evidence - output

def fit_evidence(chunks, limit=500):
    """chunks: (tokens, text), most relevant first. Whole chunks that do not fit are skipped."""
    kept, used = [], 0
    for tokens, text in chunks:
        if used + tokens <= limit:
            kept.append(text); used += tokens
    return kept

def top_p(dist, p):
    """Smallest most-likely set reaching p, renormalised."""
    kept, total = {}, 0.0
    for token, prob in sorted(dist.items(), key=lambda kv: -kv[1]):
        kept[token] = prob; total += prob
        if total >= p - 1e-9:
            break
    return {t: round(v / total, 3) for t, v in kept.items()}

def eligibility(attendance_ok, fees_cleared):
    """Stage 1 checks each mandatory condition; stage 2 decides."""
    checks = {"attendance": attendance_ok, "fees_cleared": fees_cleared}
    failed = [k for k, v in checks.items() if not v]
    return {"eligible": not failed, "failed": failed}

if __name__ == "__main__":
    print("remaining tokens:", remaining())
    print("top-p 0.8:", top_p({"notice": .5, "portal": .3, "office": .15, "banana": .05}, .8))
    print("one condition met:", eligibility(True, False))
