The booking API incorrectly rejects adjacent reservations. Fix `overlaps` so
reservations use half-open intervals [start, end): ending exactly when another
starts is allowed, actual overlaps are rejected. Keep the existing public
function and integer-minute interface. Invalid requested intervals (end <=
start) must raise ValueError. Do not mutate the existing reservations. Add or
adjust useful regression coverage and run the existing unittest command.
