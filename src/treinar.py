"""Ajuste fino do YOLOv11n ao VisDrone2019-DET nas Configurações A e B.

Os hiperparâmetros abaixo foram extraídos dos próprios arquivos de pesos
publicados (campo `train_args`), gerados com o Ultralytics 8.3.105.
As duas configurações diferem apenas em épocas, tamanho do lote, lr0 e lrf.

Uso:
    python src/treinar.py --config A
    python src/treinar.py --config B

Antes, prepare o conjunto só com veículos (ver docs/REPRODUCAO.md):
    python src/preparar_visdrone.py
"""

import argparse

from ultralytics import YOLO

COMUNS = dict(
    data="configs/VisDrone_veiculos.yaml",
    imgsz=640,
    optimizer="AdamW",
    dropout=0.1,
    weight_decay=0.0005,
    momentum=0.937,
    warmup_epochs=3.0,
    amp=True,
    pretrained=True,
    seed=0,
    deterministic=True,
    patience=100,
    workers=8,
    device=0,
)

CONFIGURACOES = {
    "A": dict(epochs=150, batch=32, lr0=0.005, lrf=0.1),
    "B": dict(epochs=100, batch=16, lr0=0.01, lrf=0.01),
}


def main():
    p = argparse.ArgumentParser(description="Treina o YOLOv11n no VisDrone.")
    p.add_argument("--config", choices=CONFIGURACOES, required=True)
    args = p.parse_args()

    model = YOLO("yolo11n.pt")  # pesos pré-treinados no COCO
    model.train(**COMUNS, **CONFIGURACOES[args.config], name=f"config{args.config}")


if __name__ == "__main__":
    main()
