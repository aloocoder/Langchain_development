import torch

print("Torch version:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("Using GPU:", torch.cuda.get_device_name(0))
    # Create a tensor and move it to GPU
    a = torch.rand(10000, 10000)
    a = a.to("cuda")
    print("Tensor moved to GPU and created successfully.")
else:
    print("CUDA not available. Using CPU.")
