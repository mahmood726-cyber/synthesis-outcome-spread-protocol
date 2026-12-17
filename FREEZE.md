# Freeze record, study 42

Frozen 17 December 2026 by an AI system. **No treatment-versus-placebo comparison of SDs, CVs or means had been
computed, printed or inspected on the real data.** `data/pairs.json` and `results/results.json` did not exist.
The extraction code had read arm values in memory to apply eligibility (size, non-zero dispersion, sign of the mean)
and printed counts only.

This is a local record. It is **not** an external timestamp: the public deposit is the owner's decision.

## SHA-256
```
82614a5725ca3428489d8f8e4e8c493fa2703a6e473a28fdd7792b3733bfa54d  PROTOCOL.md
31c006ccc2a6f64feaaf757e35de41c5bd622776dc0cdf3087a28d3449126cfb  NOVELTY.md
c87e1cb73fd5db501ddf83a3960c93dc89f716e131422921cf28485b41c67df8  code/download.py
e71ab9a82170fea41362f9b2da5d5f4656b96b1d44734cfad46659b59c43c02f  code/rules.py
fe22a8f949042366ed77af61c6577e9b3827c9d20d5f9457611aef8cd5d99388  code/extract.py
5aaf73b2b066d887724eeb6d816e08fd4213df6017a2ff8bd3a1563c879f7229  code/analyse.py
c5135ec1a4d30cb71dad32499fa26a7a6f384b8e7df0afad16e34c72ca2fb3c4  code/check.R
832c6e220af8daa56b65e10a9de552065ea2da6feefb2ac30dd1c4a2400b2b85  code/test_code.py
d74146a58bc87e542854ff8da0e2b4b5ac588338f69265fab28ff3c92f0ae299  data/manifest.json
4f2a6fd15d0ce885dbd311ba6c519f7146be3f3ce4f2b8f2af5bb9f6c108f090  results/counts.json
```
Raw data: 36 gzip files, not committed; their SHA-256 values are in `data/manifest.json` (hashed above).

## State at freeze
- Synthetic-data tests: 25 passed (`python -m pytest -q code/test_code.py`), including agreement of `analyse.py`
  with `check.R`.
- Eligible trials: 3,328 (change from baseline 1,883; final value with CV ratio 1,291; final value without 154).
- Software: Python 3.13.13, numpy 2.4.6, scipy 1.17.1, R 4.6.0, metafor 5.0.1.
