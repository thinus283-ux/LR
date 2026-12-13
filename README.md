# Dark Quantum Gravity 1.3 — Final Integrated Edition, Revision 27

**Author:** Thinus Pieterse  
**Edition:** 12 December 2026  
**Framework:** Unified four-dimensional Jordan-frame theory

This repository is dedicated to **Dark Quantum Gravity 1.3**. The controlling publication is the Final Integrated Edition, Revision 27.

## Theory architecture

DQG is a four-dimensional Jordan-frame construction with one parent action, one dynamical metric, the Standard Model, a nonminimal Higgs-curvature interaction and one secluded pure SU(2)D gauge sector. The curvature-squared term carries the scalaron degree of freedom.

The physical sequence connects ultraviolet gravity–matter flow and primordial curved-spacetime quantum evolution to SU(2)D confinement, six-state chemistry and relativistic Boltzmann kinetics, cosmological inference, nonlinear halo evolution and galaxy observables. The six A31 configurations remain individually resolved in their phase-space populations; their stress tensors sum to one dark-sector source for the common metric.

## Revision 27: A31 transport integration

- 21 unordered A31 pairs: six self-pairs and fifteen mixed pairs.
- Two effective spin-independent central Yukawa variants.
- Ten relative-velocity nodes from 1 to 17,500 km s−1.
- 420 pair/variant/velocity transport rows.
- Population-weighted collision matrices at 72×72 and 120×120.
- Ten collision invariants.
- 18/18 configured integration checks passed.
- Maximum N=6/N=10 common-basis residual: 5.255505659069×10⁻¹⁷.

Appendix J records this as the moment-based integration of effective Yukawa transport moments and distinguishes it from the higher-resolution microscopic differential-amplitude calculation.

## Controlling records

| Quantity | Revision 27 reference |
|---|---:|
| Mχ | 3.0 × 10¹³ GeV |
| ζ | −245.330646335 |
| gD(Mχ) | 0.5524739133 |
| Accepted ΩD h² | 0.1088852251 |
| R26 σevent/m₀ | 0.4406590133 cm² g⁻¹ |

The canonical A31 degeneracies are (1, 1, 5, 1, 5, 5). The six-state order, common-scale masses, accepted R3 arrays and accepted inference records are specified in the publication.

## Colab notebooks

- `notebooks/DQG_R27_A31_Transport_Results_Audit.ipynb` — read-only checks of saved R27 transport and integration products.
- `notebooks/DQG_R3_Six_Species_Source_Audit.ipynb` — read-only checks of the accepted R3-v2 six-species arrays.
- `notebooks/DQG_1_3_Accepted_Inference_Record.ipynb` — displays the accepted convergence records without launching a new inference chain.

These notebooks inspect existing Drive outputs. They do not rerun R3, launch Cobaya/CAMB or start MCMC.

## Citation

Pieterse, Thinus (2026). *Dark Quantum Gravity 1.3: Final Integrated Edition, Revision 27*. 12 December 2026.

## Publication files

This repository commit publishes the DQG 1.3 Revision 27 project landing page, citation/reproducibility metadata and the three Colab audit notebooks. The complete 80-page PDF and editable Overleaf source ZIP remain in the accompanying Revision 27 release bundle and are not yet stored as binary assets in this GitHub repository.
