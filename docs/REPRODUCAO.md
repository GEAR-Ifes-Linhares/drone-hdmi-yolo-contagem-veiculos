# Reprodução do treino e da validação

## 1. Baixar o VisDrone

As imagens e anotações não são redistribuídas neste repositório. Consulte o [projeto oficial do VisDrone](https://github.com/VisDrone/VisDrone-Dataset) para obter os dados e verificar as condições de uso. Para conferir apenas o AP por classe, basta a partição `VisDrone2019-DET-val`, com 548 imagens e suas anotações. Ela também está disponível no [espelho do Ultralytics](https://github.com/ultralytics/assets/releases/download/v0.0.0/VisDrone2019-DET-val.zip). Depois de converter as anotações para o formato YOLO e manter as oito classes de veículos com os IDs originais, a validação deve conter 24.790 instâncias. Não é necessário baixar os dados de treino nem treinar novamente para avaliar os pesos publicados.

Para preparar o conjunto de treino e validação, o Ultralytics baixa o VisDrone2019-DET e converte os rótulos para o formato YOLO (cerca de 2,3 GB):

```bash
python -c "from ultralytics.data.utils import check_det_dataset; check_det_dataset('VisDrone.yaml')"
```

A mensagem final informa onde o conjunto foi salvo (em geral, `datasets/VisDrone`).

## 2. Manter só as classes de veículos

O artigo usa as 8 classes de veículos (bicicleta, carro, van, caminhão, triciclo, triciclo com cobertura, ônibus e motocicleta) e exclui pedestre e pessoa:

```bash
python src/preparar_visdrone.py --origem datasets/VisDrone --destino datasets/VisDrone_veiculos
```

A validação deve ficar com **24.790** instâncias, como no artigo. A numeração original das classes é mantida (3 = carro, 9 = moto etc.), por isso o programa de detecção usa os índices 3 a 9.

## 3. Treinar

```bash
python src/treinar.py --config A   # 150 épocas, lote 32
python src/treinar.py --config B   # 100 épocas, lote 16
```

Os resultados ficam em `runs/detect/configA` e `runs/detect/configB`. O Ultralytics guarda os pesos da época de melhor desempenho em `weights/best.pt`.

Tempos observados numa RTX 2060 (6 GB): 16,4 h para a A e 3,0 h para a B. A época da A foi, em média, 3,7 vezes mais lenta que a da B; a causa não foi investigada.

## 4. Validar

```bash
python src/validar.py --pesos pesos/yolo11n_visdrone_configA.pt
python src/validar.py --pesos pesos/yolo11n_visdrone_configB.pt
```

Valores esperados (validação, %):

| Modelo | P | R | mAP@0,5 | mAP@0,5:0,95 |
|---|---|---|---|---|
| Configuração A | 46,7 | 35,6 | 35,4 | 22,2 |
| Configuração B | 43,9 | 34,4 | 34,0 | 21,2 |

Esses números foram registrados durante o treino e estão gravados nos arquivos `.pt` (campo `train_metrics`). Pequenas diferenças são esperadas entre máquinas e versões.

## 5. Medir o tempo de processamento

Com um vídeo gravado de um voo:

```bash
python src/deteccao_tempo_voo.py --pesos pesos/yolo11n_visdrone_configA.pt --fonte voo.mp4 --registro tempos.csv
```

O CSV traz, por quadro, os tempos de pré-processamento, inferência e pós-processamento informados pelo Ultralytics e o tempo total do laço (`laco_ms`). Só o `laco_ms` inclui o rastreador, a captura e a exibição.

## Versões

| Pacote | Versão |
|---|---|
| Python | 3.12.7 |
| Ultralytics | 8.3.105 (registrado nos pesos) |
| PyTorch | compilado para CUDA 11.8 |
| OpenCV | `opencv-python` |
