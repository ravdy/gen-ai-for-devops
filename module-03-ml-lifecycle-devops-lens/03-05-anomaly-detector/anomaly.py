# Train a tiny anomaly detector on fake CPU data (same code as the Colab notebook)
import sys, os, joblib
import numpy as np, pandas as pd
from sklearn.ensemble import IsolationForest

contamination = float(sys.argv[1]) if len(sys.argv) > 1 else 0.01

np.random.seed(42)
cpu = np.random.normal(loc=40, scale=5, size=500)   # normal CPU around 40%
cpu[[100, 250, 400]] = [95, 92, 98]                 # inject 3 spikes
df = pd.DataFrame({'minute': range(500), 'cpu': cpu.round(1)})

model = IsolationForest(contamination=contamination, random_state=42)
df['anomaly'] = model.fit_predict(df[['cpu']])     # -1 = anomaly, 1 = normal
flagged = df[df['anomaly'] == -1]
print(f"contamination={contamination}: {len(flagged)} minutes flagged")
print(flagged[['minute', 'cpu']].to_string(index=False))

joblib.dump(model, 'cpu_anomaly_v1.joblib')
print('model saved:', os.path.getsize('cpu_anomaly_v1.joblib'), 'bytes')
