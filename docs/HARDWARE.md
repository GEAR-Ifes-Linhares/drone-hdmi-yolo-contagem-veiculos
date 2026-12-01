# Montagem do hardware

![Montagem em bancada](img/bancada_conexao.jpg)

## Equipamentos usados

| Item | Modelo |
|---|---|
| Drone | DJI Mavic 2 Zoom |
| Controle remoto | DJI Smart Controller (tem saída HDMI) |
| Enlace drone → controle | OcuSync 2.0 (rádio, padrão do fabricante) |
| Adaptador de captura | Adaptador HDMI → USB genérico, compatível com UVC |
| Computador de campo | Notebook Intel Core i5-9300H, 16 GB de RAM, NVIDIA GTX 1650 (4 GB) |
| Computador de treino | Desktop Intel Core i7-9700, 64 GB de RAM, NVIDIA RTX 2060 (6 GB) |
| Sistema operacional | Windows |

## Ligação

1. Ligue o drone e o Smart Controller normalmente; a imagem da câmera deve aparecer na tela do controle.
2. Conecte um cabo HDMI da saída HDMI do controle à entrada HDMI do adaptador.
3. Conecte o adaptador a uma porta USB do notebook.
4. O Windows reconhece o adaptador como uma câmera. Para descobrir o índice dele no OpenCV, teste `--camera 0`, `1`, `2`... até aparecer a imagem do controle.

Não é preciso instalar driver, aplicativo da DJI nem SDK: o adaptador entrega o vídeo como uma webcam comum.

## Observações

- O sistema deve funcionar com outros drones cujo controle tenha saída de vídeo HDMI.
- O programa lê o vídeo em 640×480. Resoluções maiores ajudam a detectar veículos pequenos, mas aumentam o tempo de processamento.
- Em alguns controles, a saída HDMI espelha a tela inteira, com a interface sobreposta ao vídeo. Verifique o seu modelo.
- Respeite as regras locais de voo. No Brasil: ANAC (cadastro SISANT) e DECEA.
