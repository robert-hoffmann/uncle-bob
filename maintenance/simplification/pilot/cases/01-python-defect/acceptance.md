Frozen before model runs. Existing overlap behavior remains correct for partial,
contained, and enclosing intervals; adjacency on either side is not overlap;
invalid requested intervals raise ValueError; existing input is unchanged.
The verifier exercises public outcomes, not the chosen comparison expression.
Review whether added tests reproduce the actual boundary bug rather than mock
`overlaps` or assert implementation text. No test-count requirement.
