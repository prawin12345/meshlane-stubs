from .._common import warn as warn
from .._helpers import register_format as register_format
from .._mesh import CellBlock as CellBlock, Mesh as Mesh
from os import PathLike

def read(filename: str | PathLike[str]) -> Mesh: ...
def write(filename: str | PathLike[str], mesh: Mesh, add_global_ids: bool = True, compression: str = 'gzip', compression_opts: int = 4) -> None: ...
