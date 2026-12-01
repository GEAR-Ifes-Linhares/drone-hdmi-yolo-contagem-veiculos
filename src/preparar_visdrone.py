"""Gera a versão do VisDrone usada no treino: só as 8 classes de veículos.

Remove dos rótulos (formato YOLO) as linhas das classes 0 (pedestre) e
1 (pessoa), mantendo a numeração original das demais (3 = carro, etc.), para
que os índices continuem compatíveis com o programa de detecção.

Pré-requisito: o VisDrone original já baixado e convertido para o formato
YOLO. O próprio Ultralytics faz isso (cerca de 2,3 GB):
    python -c "from ultralytics.data.utils import check_det_dataset; check_det_dataset('VisDrone.yaml')"
Ele informa a pasta onde salvou; passe-a em --origem.

Uso:
    python src/preparar_visdrone.py --origem datasets/VisDrone --destino datasets/VisDrone_veiculos

Observação: reconstrução do procedimento do TCC. Os pesos publicados têm os 10
nomes de classe do VisDrone e foram treinados sem filtro de classes, mas as
métricas do artigo cobrem só os 8 veículos (24.790 instâncias na validação),
o que indica rótulos com pedestre e pessoa removidos. Ver docs/REPRODUCAO.md.
"""

import argparse
import shutil
from pathlib import Path

EXCLUIR = {"0", "1"}  # pedestrian, people
PARTICOES = ["VisDrone2019-DET-train", "VisDrone2019-DET-val", "VisDrone2019-DET-test-dev"]


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--origem", default="datasets/VisDrone")
    p.add_argument("--destino", default="datasets/VisDrone_veiculos")
    args = p.parse_args()
    origem, destino = Path(args.origem), Path(args.destino)

    for part in PARTICOES:
        if not (origem / part).exists():
            print(f"Ignorando {part} (não encontrado).")
            continue
        img_dst = destino / part / "images"
        if not img_dst.exists():
            shutil.copytree(origem / part / "images", img_dst)
        lbl_dst = destino / part / "labels"
        lbl_dst.mkdir(parents=True, exist_ok=True)
        instancias = 0
        for f in (origem / part / "labels").glob("*.txt"):
            linhas = [l for l in f.read_text(encoding="utf-8").splitlines() if l and l.split()[0] not in EXCLUIR]
            instancias += len(linhas)
            (lbl_dst / f.name).write_text("\n".join(linhas) + ("\n" if linhas else ""), encoding="utf-8")
        print(f"{part}: {instancias} instâncias de veículos")


if __name__ == "__main__":
    main()
