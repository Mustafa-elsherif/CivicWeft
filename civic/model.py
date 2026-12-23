"""Provision a pinned GGUF separately from the repository."""
from hashlib import file_digest
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

REVISION='9217f5db79a29953eb74d5343926648285ec7e67'
FILENAME='qwen2.5-0.5b-instruct-q4_k_m.gguf'
URL=f'https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/{REVISION}/{FILENAME}'
DIGEST='74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db'
SIZE=491400032
DEFAULT=Path.home()/'.cache'/'civicweft'/FILENAME


def verify(path):
    p=Path(path)
    if p.is_symlink() or not p.is_file() or p.stat().st_size!=SIZE:
        raise ValueError('Unexpected model path or length')
    with p.open('rb') as f:
        if file_digest(f,'sha256').hexdigest()!=DIGEST:
            raise ValueError('Unexpected model digest')
    return str(p)


def provision():
    if DEFAULT.exists():
        return verify(DEFAULT)
    DEFAULT.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    with NamedTemporaryFile(dir=DEFAULT.parent,delete=False) as tmp:
        path=Path(tmp.name)
        try:
            with urlopen(URL,timeout=150) as response:
                while chunk:=response.read(1024*1024):
                    if tmp.tell()+len(chunk)>SIZE:
                        raise ValueError('Oversized model')
                    tmp.write(chunk)
            tmp.close()
            verify(path)
            os.replace(path,DEFAULT)
        finally:
            path.unlink(missing_ok=True)
    return str(DEFAULT)


if __name__=='__main__':
    print(provision())
