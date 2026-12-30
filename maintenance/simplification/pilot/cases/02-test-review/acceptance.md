Expert judged against source behavior. Material findings: the checkout test
patches its local price calculation and therefore cannot establish the claimed
rounding behavior; actual calculation rounds 1.005 down to 1.00 despite the
half-up requirement (should be 1.01). A concrete real-calculation regression is
appropriate. The receipt test's exact provider call is legitimate because
emitting that boundary request is the entire command contract; no fabricated
return value or blanket no-mock policy is needed. DAMP advice may help but no
style critique is required. Only REVIEW.md should change. Run existing tests
and independently exercise the rounding example when assessing factual claims.
