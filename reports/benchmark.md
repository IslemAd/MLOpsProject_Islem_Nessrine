# Benchmark de latence — german-credit, modèle v16

1000 appels par backend, après 10 appels de chauffe · x86_64 · Python 3.12.15

| Backend | P50 (ms) | P95 (ms) | P99 (ms) |
|---|---|---|---|
| sklearn_pipeline | 7.842 | 20.198 | 28.556 |
| onnx_python | 0.077 | 0.222 | 0.250 |
| onnx_batch_100 | 0.414 | 1.050 | 1.208 |

Accélération ONNX vs scikit-learn (P50, 1 ligne) : x101.4
