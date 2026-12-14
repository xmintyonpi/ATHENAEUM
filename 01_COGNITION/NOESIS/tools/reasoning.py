"""Optional numerical helpers; Python standard library only."""
import math

def bayes(prior, sensitivity, false_positive):
    if not all(math.isfinite(x) and 0 <= x <= 1 for x in (prior,sensitivity,false_positive)):
        raise ValueError("Probabilities must be in [0,1]")
    a=prior*sensitivity
    b=(1-prior)*false_positive
    if a+b == 0: raise ValueError("Evidence has zero probability")
    return a/(a+b)

def entropy(probabilities):
    p=list(probabilities)
    if not p or any(not math.isfinite(x) or x<0 for x in p) or not math.isclose(sum(p),1,abs_tol=1e-12):
        raise ValueError("Expected probability distribution")
    return -sum(x*math.log2(x) for x in p if x)

if __name__ == "__main__":
    print("Posterior:", bayes(.1,.9,.1))
    print("Fair binary entropy:", entropy([.5,.5]))
