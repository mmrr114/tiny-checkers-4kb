# Checkers engine (4 KB)

Bitboard alpha-beta engine for the make.fun tiny-checkers bounty.
Iterative deepening with a fixed node budget (10k/14k/22k by phase),
transposition table, killer moves, PVS + LMR, capture-extended
quiescence, and a material + piece-square + endgame-trade evaluation.
Deterministic: no clock, no unseeded randomness.
