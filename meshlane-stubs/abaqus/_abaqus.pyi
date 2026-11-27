import numpy as np
from ..__about__ import __version__ as __version__
from .._common import num_nodes_per_cell as num_nodes_per_cell, warn as warn
from .._exceptions import ReadError as ReadError
from .._files import is_buffer as is_buffer, open_file as open_file
from .._helpers import register_format as register_format
from .._mesh import CellBlock as CellBlock, Mesh as Mesh
from numpy.typing import NDArray as NDArray
from os import PathLike
from typing import IO

abaqus_to_meshio_type: dict[str, str]
meshio_to_abaqus_type: dict[str, str]

def read(filename: str | PathLike[str] | IO[bytes]) -> Mesh:
    """Reads a Abaqus inp file."""
def read_buffer(f: IO[str]) -> Mesh: ...
def merge(mesh: Mesh, points: np.ndarray, cells: list[CellBlock], point_sets: dict[str, NDArray[np.integer]]) -> tuple[np.ndarray, list[CellBlock]]:
    """Append an external :class:`Mesh` (from *INCLUDE) into the current
    ``points`` array and ``cells`` list, offsetting node indices."""
def get_param_map(word, required_keys=None):
    """
    get the optional arguments on a line

    Example
    -------
    >>> word = 'elset,instance=dummy2,generate'
    >>> params = get_param_map(word, required_keys=['instance'])
    params = {
        'elset' : None,
        'instance' : 'dummy2,
        'generate' : None,
    }
    """
def write(filename: str | PathLike[str], mesh: Mesh, float_fmt: str = '.16e', translate_cell_names: bool = True) -> None: ...
