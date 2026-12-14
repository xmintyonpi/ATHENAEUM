# Information theory
Shannon entropy quantifies uncertainty in a discrete probability distribution, not meaning, intelligence or truth.

$$H(X)=-\sum_x p(x)\log_2p(x)$$
Use the convention 0 log 0 = 0. A fair binary event has one bit of entropy; a deterministic event has zero. A binary event with probability 0.9 has about 0.469 bits.

Mutual information is $I(X;Y)=H(X)-H(X|Y)$ and measures statistical dependence. KL divergence $D_{KL}(P\|Q)=\sum_x p(x)\log_2[p(x)/q(x)]$ measures discrepancy between distributions; it is asymmetric and infinite if P assigns positive mass to an outcome assigned zero by Q.

## Bayesian learning
For hypothesis H and observation E, $P(H|E)=P(E|H)P(H)/P(E)$. If a fault occurs in 1% of cases and a detector has 90% sensitivity and 5% false-positive rate, a positive reading implies $0.009/(0.009+0.0495)\approx0.154$, not 90%. Base rates matter.

Expected information gain is the reduction in entropy averaged over possible observations. It depends on the assumed likelihood model; a misleading model can favor a poor experiment.

## Applications and explorations
Compare entropy of synthetic event streams; calculate mutual information between two sensor streams; examine how duplicate logs can exaggerate confidence without adding independent evidence. Compression does not guarantee preservation of semantic meaning. An anomaly is not proof of misconduct.

## Further reading
Claude Shannon, *A Mathematical Theory of Communication* (1948); David MacKay, *Information Theory, Inference, and Learning Algorithms* (2003), https://www.inference.org.uk/mackay/itila/ .
