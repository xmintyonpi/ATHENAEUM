# Cybernetics and systems thinking
Cybernetics concerns feedback, communication and control. A controller receives observations, estimates the state of a system, chooses an action, and observes the result. Feedback can correct errors or amplify them; a feedback loop is not automatically stable.

## Mathematical foundation
For a scalar plant, $x_{t+1}=a x_t+b u_t$, choose proportional control $u_t=-k x_t$. Then $x_{t+1}=(a-bk)x_t$. The origin is asymptotically stable exactly when $|a-bk|<1$. For a=1.2, b=1, k=0.7, the multiplier is 0.5: an initial error of 8 becomes 4, 2, 1. With k=2.5 it is -1.3: oscillations grow. This assumes exact state observation, no saturation, delay or disturbance.

A richer model is $x_{t+1}=Ax_t+Bu_t+w_t$, $y_t=Cx_t+v_t$, with process and measurement disturbances. Observability concerns reconstructing state from measurements; controllability concerns reaching states through inputs. They are different properties.

## Applications
An agent can compare intended and observed UI state, or regulate workload based on CPU temperature. Delayed feedback, noisy measurements and excessive gain can create oscillation. A read-only simulation is a useful way to explore stability before touching real systems.

## Optional experiment
Vary the controller gain in the laboratory. Compare convergence, oscillation and divergence. Extend the model with a one-step delay and derive its characteristic equation. How does the stability interval change?

## Further reading
W. Ross Ashby, *An Introduction to Cybernetics* (1956); Karl J. Åström and Richard M. Murray, *Feedback Systems* (2008), https://fbsbook.org/ .
