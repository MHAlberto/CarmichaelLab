# SageMath Status & Usage

## Availability on This Host

- **Native Windows**: SageMath does **not** ship a native Windows installer; it is not installed on Windows.
- **WSL 2 (`Debian`)**: WSL 2 Debian is present on this host, but `sage` is not installed inside Debian (installing `sagemath` via `apt` requires root/sudo privileges, which are not modified automatically per environment policy).
- **Available Alternatives Ready Now**:
  - **PARI/GP 2.19.1** (`environment/tools/pari/gp64.exe`) — the same underlying number-theory C library (`libpari`) used inside SageMath!
  - **Python (`sympy` + `gmpy2` + `mpmath`)** inside `python/.venv`.

## If You Later Install SageMath in WSL 2 Debian

```bash
sudo apt update && sudo apt install -y sagemath
sage /mnt/c/Users/Mario/Desktop/Proyectos/Conjetura/CarmichaelLab/sage/examples.sage
```

From Python (once `sage` is on PATH):
```python
from carmichaellab.bridges import call_sage
print(call_sage("print(euler_phi(360))"))
```
