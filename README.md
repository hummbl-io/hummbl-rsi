# hummbl-rsi

Recursive Self-Improvement research, governance frameworks, and monitoring for AI agent systems.

## What This Is

RSI -- the ability of an AI system to improve its own capabilities, which in turn improves its ability to improve -- is the central mechanism behind intelligence explosion scenarios. This repo contains HUMMBL's approach to:

1. **Research**: Comprehensive history and ongoing tracking of RSI developments (Good 1965 through AlphaEvolve 2025 and beyond)
2. **Detection**: Frameworks for identifying when RSI dynamics are present in deployed agent systems
3. **Governance**: Controls, circuit breakers, and monitoring for systems exhibiting self-improvement loops
4. **Measurement**: Metrics for quantifying improvement rate, recalcitrance, and takeoff dynamics

## Position in the HUMMBL Intelligence Taxonomy

RSI is not a *type* of intelligence -- it is the *mechanism* by which intelligence increases. It applies across all tiers:

| Tier | RSI Manifestation |
|------|-------------------|
| ANI (Narrow) | Hyperparameter tuning, AutoML |
| ASPI (Specific) | Domain-expert agents improving their own toolchains |
| AGI (General) | Self-modifying general reasoning systems |
| ASI (Super) | Full intelligence explosion (Good's ultraintelligent machine) |

## Structure

```
docs/
  position-paper.md     # HUMMBL's RSI research synthesis
  governance-framework.md  # Controls for RSI-capable systems
  timeline.md           # Complete chronological history
  references.md         # Bibliography
src/                    # Detection and monitoring tools
tests/                  # Validation suite
examples/               # RSI pattern examples in agent systems
```

## Key References

- Good, I.J. (1965). "Speculations Concerning the First Ultraintelligent Machine"
- Schmidhuber, J. (1987). "Evolutionary Principles in Self-Referential Learning"
- Schmidhuber, J. (2003). "Godel Machines: Fully Self-Referential Optimal Self-Improvers"
- Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*
- Chollet, F. (2017). "The Impossibility of Intelligence Explosion"
- ICLR 2026 Workshop on AI with Recursive Self-Improvement

## Related HUMMBL Repos

- [hummbl-aspi](../hummbl-aspi) -- Artificial Specific Intelligence (the tier most relevant to current RSI)
- [hummbl-agi](../hummbl-agi) -- AGI readiness and governance
- [hummbl-asi](../hummbl-asi) -- ASI containment and alignment
- [hummbl-governance](https://github.com/hummbl-io/hummbl-governance) (internal repo — fleet members only) -- Runtime safety primitives
- [hummbl-crucible](../hummbl-crucible) -- Agent maturity and trust scoring

## License

MIT
