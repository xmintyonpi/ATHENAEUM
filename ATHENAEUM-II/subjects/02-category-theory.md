# Category theory
Categories describe objects and morphisms, with identities and associative composition. For $f:A\to B$, $g:B\to C$, $h:C\to D$, associativity is $h\circ(g\circ f)=(h\circ g)\circ f$. Identity maps leave composition unchanged. The category Set contains sets and functions. A partially ordered set forms a category with one arrow $a\to b$ when $a\le b$.

## Functors and naturality
A functor F preserves identities and composition: $F(g\circ f)=F(g)\circ F(f)$. A natural transformation $\eta:F\Rightarrow G$ satisfies $G(f)\circ\eta_A=\eta_B\circ F(f)$. Products generalize pairing: for maps into A and B, there is a unique map into their product that gives those maps after projection.

## Worked example
Let f map {0,1} to {a,b} by 0→a, 1→b; let g map both a and b to 7. Then $g\circ f$ sends both 0 and 1 to 7. Composition can lose information: g has no inverse on its original domain. The Python `compose` utility models finite total functions represented by dictionaries (defined on all relevant inputs).

## Optional exploration
Represent data transformations, image pipelines, or typed interfaces as composable maps. Check associativity using three finite functions. Examine whether a proposed translation between two data representations preserves composition. Distinguish a reversible isomorphism from a lossy transformation. Category theory supplies structural language; it does not automatically prove that software implementations obey the intended laws.

Further reading: Fong and Spivak, *An Invitation to Applied Category Theory*, https://arxiv.org/abs/1803.05316 .
