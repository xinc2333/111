"""Export one or all assets into the supplied directory, using only NumPy.

python tools/render/powerworks/build.py assets/edition/powerworks [tower rotor rack transformer]
"""
import sys
from importlib import import_module
from pathlib import Path

from mesh import Mesh

if __name__ == '__main__':
    destination = Path(sys.argv[1])
    destination.mkdir(exist_ok=True, parents=True)
    for name in sys.argv[2:] or ('tower', 'transformer', 'rotor', 'rack'):
        model = Mesh()
        import_module(name).draw(model)
        model.save(destination / (name + '.npz'))
