# Visão computacional com drones: detecção e contagem de veículos em tempo de voo

Código, pesos treinados e instruções do artigo:

> B. C. Lecchi e L. V. Santana. *Visão computacional com drones: um estudo sobre a integração de tecnologias para detecção e contagem de veículos em tempo de voo.* Revista Eletrônica de Iniciação Científica em Computação (REIC), SBC. (submetido)

O sistema captura o vídeo de um drone comercial **durante o voo**, direto da saída HDMI do controle remoto, sem modificar a aeronave e sem usar o SDK do fabricante. Um computador portátil processa o vídeo com o YOLOv11n ajustado ao VisDrone e exibe as detecções e a contagem de veículos em cada quadro.

<p align="center">
  <img src="docs/img/campo_estacionamento.jpg" width="49%" alt="Processamento durante o voo sobre um estacionamento">
  <img src="docs/img/campo_via_onibus.jpg" width="49%" alt="Processamento durante o voo sobre uma via com ônibus">
</p>

## Como funciona

```
Drone DJI Mavic 2 Zoom ──OcuSync 2.0──► DJI Smart Controller ──HDMI──► Adaptador HDMI–USB (UVC)
                                                                              │ USB
                                                                              ▼
                                       Computador portátil: OpenCV → YOLOv11n (GPU) → BoT-SORT (CPU)
                                                            → caixas e contagem → tela do operador
```

O adaptador HDMI–USB é reconhecido pelo sistema operacional como uma webcam comum (classe UVC, *USB Video Class*), então o vídeo é lido pelo OpenCV como qualquer câmera. A montagem está detalhada em [`docs/HARDWARE.md`](docs/HARDWARE.md).

## Conteúdo

| Pasta | Conteúdo |
|---|---|
| `src/deteccao_tempo_voo.py` | Programa de detecção e contagem usado nos voos |
| `src/treinar.py` | Treinamento das Configurações A e B |
| `src/validar.py` | Validação dos pesos no VisDrone |
| `src/preparar_visdrone.py` | Gera o VisDrone só com as classes de veículos |
| `src/verificar_gpu.py` | Confere se o PyTorch enxerga a GPU |
| `pesos/` | Modelos treinados (Configurações A e B) |
| `configs/` | Conjunto de dados e configuração do rastreador |
| `docs/` | Montagem do hardware e guia de reprodução |
| `videos/` | Vídeos dos voos processados |

## Instalação

Testado no Windows com Python 3.12 e GPU NVIDIA (CUDA 11.8).

```bash
pip install -r requirements.txt
pip uninstall -y torch torchvision
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
python src/verificar_gpu.py   # deve mostrar "Usando dispositivo: cuda"
```

O `pip install ultralytics` instala um PyTorch só para CPU; por isso é preciso trocá-lo pela versão com CUDA, como acima.

## Uso

Com o controle ligado ao adaptador e o adaptador ligado ao computador:

```bash
python src/deteccao_tempo_voo.py --pesos pesos/yolo11n_visdrone_configA.pt --camera 1
```

- `--camera`: índice do adaptador no OpenCV. Costuma ser `1` em notebooks com webcam embutida (que fica com o `0`).
- `--fonte video.mp4`: processa um vídeo gravado, para testar sem o drone.
- `--registro tempos.csv`: salva o tempo de cada etapa por quadro.
- Tecla `q`: encerra.

## Modelos

Ambos são o YOLOv11n pré-treinado no COCO e ajustado ao VisDrone2019-DET com as 8 classes de veículos. Diferem apenas nos hiperparâmetros de treino.

| Arquivo | Épocas | Lote | `lr0` | `lrf` | P | R | mAP@0,5 | mAP@0,5:0,95 | Treino (RTX 2060) |
|---|---|---|---|---|---|---|---|---|---|
| `yolo11n_visdrone_configA.pt` | 150 | 32 | 0,005 | 0,1 | 46,7 | 35,6 | **35,4** | 22,2 | 16,4 h |
| `yolo11n_visdrone_configB.pt` | 100 | 16 | 0,01 | 0,01 | 43,9 | 34,4 | **34,0** | 21,2 | 3,0 h |

Métricas em %, no conjunto de validação do VisDrone (548 imagens). Em comum: AdamW, 640×640, *dropout* 0,1, *weight decay* 0,0005, AMP e Ultralytics 8.3.105. Os valores de treino estão gravados nos próprios arquivos `.pt`.

Nos voos, a Configuração A rodou num notebook com GTX 1650 a cerca de **26 ms por quadro** (pré-processamento + inferência + pós-processamento do detector, sem o rastreador).

Para reproduzir o treino e a validação, veja [`docs/REPRODUCAO.md`](docs/REPRODUCAO.md).

## Limitações

- A contagem é feita **por quadro**, não por veículo único: o mesmo carro é contado em cada quadro em que aparece.
- O VisDrone foi gravado na China; o desempenho no trânsito brasileiro não foi medido de forma sistemática.
- A latência total (do drone até a tela) não foi medida.

## Licença

**AGPL-3.0** ([`LICENSE`](LICENSE)), a mesma do [Ultralytics](https://github.com/ultralytics/ultralytics), do qual os pesos são derivados. O conjunto VisDrone tem licença própria e não é redistribuído aqui.

## Como citar

Veja [`CITATION.cff`](CITATION.cff) ou use o botão "Cite this repository" do GitHub.

## Agradecimentos

Instituto Federal do Espírito Santo (Ifes), Campus Linhares, e grupo GEAR.
