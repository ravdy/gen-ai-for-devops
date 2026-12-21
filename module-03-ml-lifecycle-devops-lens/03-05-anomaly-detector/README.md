# Lecture 3.5: Demo: train a tiny anomaly detector on CPU metrics

Part of [Module 03](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 3.5:** Demo: train a tiny anomaly detector on CPU metrics

## Files

| File | What it is |
|------|------------|
| `anomaly.py` | Trains an Isolation Forest on fake CPU data and saves the model file |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-03-ml-lifecycle-devops-lens/03-05-anomaly-detector
python anomaly.py            # finds the 3 injected spikes
python anomaly.py 0.05 | head -1   # a higher contamination flags more minutes
ls -lh cpu_anomaly_v1.joblib   # the model is just a file: your artifact
```

You can also run the same code as notebook cells in Google Colab; they are in the module notes.

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
