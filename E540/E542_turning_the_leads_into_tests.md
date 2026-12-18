# E542: turning the two leads from E541 into tests

## P1: does "time agitates the uniform state" show up in B's growth rule?
Test (r546, small, N up to 800, 5 runs each, transitive percolation = the simplest sequential-growth causal set): start from the unrelated state (no order relations) and count how fast growth alone creates order.
- Fixed p=0.01: ordering fraction rises with size (0.02, 0.055, 0.20 at N=200, 400, 800). Growth always stirs a fixed-p rule; the unrelated state does not survive.
- p=1/N: stays almost unrelated (0.6%, 0.4%, 0.2%), longest chain about 5 at every N. This is the "unstirred" state. It is a tuned scaling, not a free outcome.
- p=2/sqrt(N): dense (85-90% related), longest chain about 3.5 sqrt(N).
- p=10/N: order is partial and thins as N grows (0.48, 0.38, 0.30).
Reading: **yes, growth stirs the uniform state, but trivially**, whenever p times N is above about 1. The result is generic to percolation and says nothing special about the text's idea. Whether any p-rule gives a 3+1 D manifold-like set is the old open problem (E470: no growth rule picks 4D). So P1 gives **no new result**; it restates the first-stir cost (one input).
Caveats: toy model, 5 runs, no error bars, only transitive percolation.

## P4: three gunas vs flow / clock rate / texture
3! = 6 possible assignments; nothing in the framework or in the texts picks one. **Not testable**; kept as a question for Shivam (which guna is inertia/mass in the tradition?).

## Verdict
Both leads fail to become tests. The texts' principles agree with our skeleton but add no prediction. Next free block in this thread: E543-E549 / r547-r554, then the reserved E570-E579 / r575-r584.
