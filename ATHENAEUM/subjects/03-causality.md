# Causal intelligence
Observation asks what tends to occur together; intervention asks what would happen if a variable were changed; counterfactual reasoning asks what would have happened under a different action in a particular case.

A causal graph can encode assumptions: Z → X, Z → Y, X → Y. If Z is a sufficient observed adjustment set (no unblocked backdoor paths), then
$$P(Y|do(X=x))=\sum_z P(Y|X=x,Z=z)P(Z=z).$$
This requires appropriate identification assumptions, positivity and consistency. A graph is a hypothesis, not proof.

## Worked synthetic example: Simpson's paradox
| Group | A successes/total | B successes/total |
|---|---:|---:|
| Easy | 9/10 | 80/100 |
| Hard | 30/100 | 2/10 |
| Overall | 39/110 | 82/110 |
A has higher success rates within both groups (90% vs 80%, 30% vs 20%), yet lower aggregate success. With equal group weights the adjusted rates are 60% and 50%. Whether this adjustment estimates a causal effect depends on why group membership and assignment occurred.

## Applications
For software anomalies, separate UI observation, server acknowledgment and settled state. Competing explanations can include latency, synchronization errors, incorrect assumptions, accounting defects or deliberate manipulation. Collect evidence from authorized independent sources; no conclusion follows from a discrepancy alone. Randomized sandbox experiments can distinguish mechanisms where real-world intervention is inappropriate.

## Optional experiment
Reproduce the table and vary group weights. Draw causal graphs in which adjustment is appropriate, and others in which conditioning on a collider introduces bias.

## Further reading
Judea Pearl and Dana Mackenzie, *The Book of Why* (2018); Miguel Hernán and James Robins, *Causal Inference: What If*, https://miguelhernan.org/whatifbook .
