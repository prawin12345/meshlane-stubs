from .._common import warn as warn
from .._exceptions import ReadError as ReadError
from .._helpers import register_format as register_format
from meshlane import Mesh as Mesh
from os import PathLike

def read(filename: str | PathLike[str]) -> Mesh: ...
