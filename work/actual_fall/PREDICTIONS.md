# Actual fall v1 · predictions and design fixed before numerical execution

Question proposed by Rusty Williams McMurray and ChatGPT in the Memory Landscape discussion. This experiment uses the supplied classical eight-variable engine. Primary model: A at gain 1. Prespecified comparison: B at gain 1. Negative control: A at gain 0 (identical to B at gain 0).

Use one deterministic HIGH trajectory per model. Start facets at (0.60, 0.60, 0.60, 0.60), closure 0.10, both memory traces 0.01, dwelling 0.02. Integrate freely to t=200. Require mean facets >0.80 and maximum coordinate change from 120 to 200 <1e-6. At 200 multiply each of the four facets by 0.01 in one instantaneous, external shock. Preserve closure, both traces and dwelling exactly in stored logit coordinates. Restart the autonomous clock at zero. In a paired copy, reset only the two traces to 0.01 once, then release them. Neither arm uses any clamp. No shock tuning or retries with different physics if LOW is missed.

Eligibility: each unassisted arm must have mean facets <0.01, both traces <0.01 and dwelling >0.99 at t=120 and 200. Maximum coordinate change between these endpoints must be <1e-5. Report ineligible cases and leave dependent predictions untested. A fall here means LOW capture after the imposed shock; its onset is externally caused.

At waits 0, 1, 2, 4, 8, 20, 40, measure the minimum positive increment to facet 1 on the original 0.01 grid (upper bound 0.96, facet ceiling 0.98). No-push is evaluated first. Crossing = mean facets >0.5 after 80 time units. Use integer hundredths for comparisons. Use the original monotone-threshold bisection, independently check the winning grid point and the adjacent lower point, and check whether the winner is still HIGH after 160 time units. Preserve endpoints and solver success for every integration. Every intervention begins from a copy.

F1: all three models reach stable HIGH and both paired arms reach stable LOW without help.
F2 (primary): in A, keeping earned memory lowers the immediate required push by at least 0.05 relative to reset.
F3: in B, keeping earned memory raises the immediate push by at least 0.04 relative to reset.
F4: by wait 40 the absolute paired gap is at most one grid step in both A and B.
F5: at gain zero, kept and reset threshold sequences match at all seven waits.
Descriptive only: earliest sampled wait at minimum push, all intermediate differences, paired states at each wait, adjacent-grid checks, and winner persistence. No forecast about a U-shape.
