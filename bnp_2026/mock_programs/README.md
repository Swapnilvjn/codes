# BNP Mock Interview Programs

Quick set of advanced Python examples for AI/ML interview practice.

Requirements:

- Python 3.8+
- numpy, pandas, scikit-learn, joblib

Install:

```bash
pip install -r requirements.txt
```

Files:

- `data_pipeline.py` — streaming CSV reader and preprocessing generator
- `ml_pipeline_sklearn.py` — sklearn training + grid search, saves `model.pkl`
- `lightweight_nn_numpy.py` — small MLP implemented in NumPy (no heavy deps)
- `inference_server.py` — minimal HTTP server that serves `model.pkl` predictions
- `profiling_optimization.py` — timing and vectorization examples

Quick runs:

```bash
python ml_pipeline_sklearn.py   # trains and writes model.pkl
python inference_server.py     # starts server on :8000 (requires model.pkl)
python lightweight_nn_numpy.py  # trains small numpy MLP
python profiling_optimization.py
```
