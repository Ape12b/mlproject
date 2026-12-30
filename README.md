# Student performance ML learning project

A historical Python experiment separating exploratory notebooks from a partial package scaffold. The [exploration](src/notebook/eda_student_performance.ipynb) and [training notebook](src/notebook/model_training.ipynb) work with the student-performance dataset in `src/notebook/data/`. The package includes logging, a custom exception helper and placeholders for ingestion, transformation and model-training stages. It does not currently implement a complete reproducible train/predict pipeline.

## Explore locally

```bash
python -m venv .venv
# Activate the environment using your platform's shell command
python -m pip install -r requirements.txt
```

Open the notebooks from the repository root with a notebook-capable editor; notebook-specific imports may need additional dependencies depending on the original environment. `python hello.py` intentionally raises a division-by-zero exception to demonstrate the custom exception helper.

## Next milestone

Extract the notebook stages into a deterministic train/holdout experiment, preserving the original learning artifact. Fix random seeds, keep preprocessing fitted only on training rows, record the dataset provenance and split once, and add a network-free regression test before attaching a score to the portfolio. No model accuracy or data-use rights are asserted by this README.
