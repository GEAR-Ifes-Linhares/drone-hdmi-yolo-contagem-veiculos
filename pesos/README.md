# Pesos treinados

| Arquivo | Configuração | mAP@0,5 (val.) | Gerado em |
|---|---|---|---|
| `yolo11n_visdrone_configA.pt` | A (150 épocas, lote 32) | 35,4% | 15/04/2025 |
| `yolo11n_visdrone_configB.pt` | B (100 épocas, lote 16) | 34,0% | 29/04/2025 |

YOLOv11n (Ultralytics 8.3.105), pré-treinado no COCO e ajustado ao VisDrone2019-DET. Os nomes das 10 classes do VisDrone foram mantidos; o modelo foi treinado e é usado só com as classes de veículos (índices 2 a 9). Nos voos, a inferência usa os índices 3 a 9, deixando a bicicleta de fora.

Nomes originais: `configA_best_vd.pt` e `configB_best_vd_v2.pt`.

Licença: AGPL-3.0, herdada do Ultralytics.
