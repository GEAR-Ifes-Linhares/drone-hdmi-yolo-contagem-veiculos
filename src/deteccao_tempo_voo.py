"""Detecção e contagem de veículos em tempo de voo.

Lê o vídeo da saída HDMI do controle remoto do drone (capturado por um
adaptador HDMI-USB, visto pelo sistema como uma câmera UVC), executa o
YOLOv11n ajustado ao VisDrone no modo de rastreamento do Ultralytics
(rastreador BoT-SORT, padrão da biblioteca) e exibe as caixas e a contagem
de veículos do quadro corrente.

É o programa do Apêndice C do TCC, com duas mudanças: o caminho dos pesos e o
índice da câmera passaram a ser argumentos de linha de comando, e o tempo
médio por etapa informado pelo Ultralytics pode ser registrado em arquivo.

Uso:
    python src/deteccao_tempo_voo.py --pesos pesos/yolo11n_visdrone_configA.pt --camera 1

Encerrar: tecla "q" na janela de exibição.
"""

import argparse
import csv
import time

import cv2
import torch
from ultralytics import YOLO

# Classes do VisDrone mantidas na inferência (veículos automotores).
# 0 pedestre e 1 pessoa nunca são detectados; 2 bicicleta é descartada aqui.
CLASSES_AUTOMOVEIS = [3, 4, 5, 6, 7, 8, 9]
NOMES = {
    3: "Carro",
    4: "Van",
    5: "Caminhao",
    6: "Triciclo",
    7: "Triciclo c/ Cobertura",
    8: "Onibus",
    9: "Moto",
}
COR = (0, 255, 255)  # amarelo (BGR)


def ler_argumentos():
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--pesos", required=True, help="arquivo .pt do modelo treinado")
    p.add_argument("--camera", type=int, default=1, help="índice do adaptador HDMI-USB no OpenCV (padrão: 1)")
    p.add_argument("--fonte", help="arquivo de vídeo, em vez da câmera (para testes sem drone)")
    p.add_argument("--largura", type=int, default=640)
    p.add_argument("--altura", type=int, default=480)
    p.add_argument("--registro", help="arquivo CSV para salvar os tempos por quadro (opcional)")
    return p.parse_args()


def main():
    args = ler_argumentos()

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Usando dispositivo: {device}")

    model = YOLO(args.pesos)
    model.to(device)

    cap = cv2.VideoCapture(args.fonte if args.fonte else args.camera)
    if not cap.isOpened():
        raise SystemExit("Não foi possível acessar a fonte de vídeo.")
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, args.largura)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, args.altura)
    print(f"Resolução: {args.largura}x{args.altura} | FPS informado: {cap.get(cv2.CAP_PROP_FPS):.2f}")

    registro = None
    if args.registro:
        registro = open(args.registro, "w", newline="", encoding="utf-8")
        escritor = csv.writer(registro)
        escritor.writerow(["quadro", "preprocess_ms", "inference_ms", "postprocess_ms", "laco_ms", "contagem"])

    n = 0
    try:
        while cap.isOpened():
            t0 = time.perf_counter()
            ok, frame = cap.read()
            if not ok:
                print("Fim do vídeo ou falha na captura.")
                break

            results = model.track(
                source=frame, persist=True, stream=False, device=device,
                classes=CLASSES_AUTOMOVEIS, verbose=False,
            )
            r = results[0]

            contagem = 0
            for box in r.boxes:
                cls = int(box.cls)
                if cls not in CLASSES_AUTOMOVEIS:
                    continue
                contagem += 1
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = box.conf.item()
                nome = NOMES.get(cls, "Desconhecido")
                rotulo = f"ID {int(box.id.item())} - {nome}: {conf:.2f}" if box.id is not None else f"{nome}: {conf:.2f}"
                cv2.rectangle(frame, (x1, y1), (x2, y2), COR, 2)
                cv2.putText(frame, rotulo, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, COR, 2)

            cv2.putText(frame, f"Automoveis detectados: {contagem}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, COR, 2)
            cv2.imshow("YOLOv11 - deteccao em tempo de voo", cv2.resize(frame, (660, 360)))

            if registro:
                s = r.speed  # ms por etapa, apenas do detector (não inclui o BoT-SORT)
                laco = (time.perf_counter() - t0) * 1000
                escritor.writerow([n, f"{s['preprocess']:.2f}", f"{s['inference']:.2f}",
                                   f"{s['postprocess']:.2f}", f"{laco:.2f}", contagem])
            n += 1

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
        if registro:
            registro.close()
            print(f"Tempos salvos em {args.registro} ({n} quadros).")


if __name__ == "__main__":
    main()
