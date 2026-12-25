"""Download and verify the two Figshare files used by the notebooks."""

import hashlib
import os
from pathlib import Path
import ssl
import tempfile
from urllib.request import urlopen


FILES = {
    "151673": (33285530, 118294839, "3f92fe3f8e4e344e7902e3784fd9c7573e03f2897d307fc914fd32fd40544916"),
    "osmFISH_cortex": (33285521, 1032688, "ee37d704078bcd04ddb9c038cfe1e4a41c8ac4778cd75b6cbf7d028ebfda7a10"),
}


def _verify(path, size, checksum):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    if path.stat().st_size != size or digest.hexdigest() != checksum:
        raise ValueError(f"Unexpected file size or SHA-256 for {path}. Check the file before retrying.")


def example_path(name, directory=Path(__file__).resolve().parents[2] / "data"):
    """Return a verified local H5AD file, fetching it only if absent."""
    if name not in FILES:
        raise ValueError(f"Choose one of: {', '.join(FILES)}")
    file_id, size, checksum = FILES[name]
    path = Path(directory) / f"{name}.h5ad"
    if path.exists():
        _verify(path, size, checksum)
        return path

    path.parent.mkdir(parents=True, exist_ok=True)
    context = ssl.create_default_context()
    system_certs = Path("/etc/ssl/certs/ca-certificates.crt")
    if system_certs.is_file():
        context.load_verify_locations(cafile=str(system_certs))
    url = f"https://ndownloader.figshare.com/files/{file_id}"
    stream = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    temporary = Path(stream.name)
    try:
        with stream, urlopen(url, timeout=120, context=context) as response:
            if not response.geturl().startswith("https://"):
                raise ValueError("Dataset downloads require HTTPS")
            for block in iter(lambda: response.read(1024 * 1024), b""):
                if stream.tell() + len(block) > size:
                    raise ValueError(f"Download exceeds expected size for {name}")
                stream.write(block)
        _verify(temporary, size, checksum)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)
    return path
