"""Avalia os pesos publicados no conjunto de validação do VisDrone.

Reproduz as métricas globais do artigo (P, R, mAP@0,5 e mAP@0,5:0,95) e gera
o AP por classe. Usa o conjunto só com veículos (configs/VisDrone_veiculos.yaml);
o Ultralytics calcula o mAP apenas sobre as classes presentes nos rótulos,
ou seja, as 8 classes de veículos.

Uso:
    python src/validar.py --pesos pesos/yolo11n_visdrone_configA.pt
"""

import argparse

from ultralytics import YOLO


def main():
    p = argparse.ArgumentParser(description="Validação no VisDrone (8 classes de veículos).")
    p.add_argument("--pesos", required=True)
    p.add_argument("--dados", default="configs/VisDrone_veiculos.yaml")
    args = p.parse_args()

    YOLO(args.pesos).val(data=args.dados, imgsz=640, split="val", plots=True)


if __name__ == "__main__":
    main()
