"""Confere se o PyTorch reconhece a GPU (Apêndice A.5 do TCC)."""

import torch

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Usando dispositivo: {device}")
if device == "cuda":
    print(f"GPU: {torch.cuda.get_device_name(0)} | CUDA {torch.version.cuda}")
