"""Produce an allowlisted, reproducible CLI and local MCP distribution."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
MODULES = ('__init__ __main__ agent brief compare decoder entities model '
           'normalize route scope series store').split()
FILES = ['server.py', 'LICENSE', 'SECURITY.md', 'docs/DATA.md',
         'requirements-llm.txt', 'web/catalog.json', 'web/router.json',
         'web/facts.json'] + [f'civic/{name}.py' for name in MODULES]
GUIDE = """# CivicWeft local tools

Extract all files. In this directory use Python 3.12 to run

    python -m civic 'Egypt and Kenya electricity 2020'

For MCP, create a virtual environment, install requirements.txt and configure
your stdio client to launch its Python interpreter with the absolute path
to server.py. Read SECURITY.md and docs/DATA.md before sharing results.

For optional local inference, install requirements-llm.txt, then run
python -m civic.model to download the pinned GGUF before using --llm.
Weights, development datasets and the dashboard are excluded.

Full source and attribution at https://github.com/Mustafa-elsherif/CivicWeft
"""


def build(destination):
    destination.mkdir(parents=True, exist_ok=True)
    archive = destination / 'CivicWeft-Tools-v1.0.0.zip'
    deps = (ROOT / 'requirements.txt').read_text().splitlines()
    mcp, = [item for item in deps if item.startswith('mcp==')]
    with ZipFile(archive, 'w') as out:
        def write(name, data):
            info = ZipInfo('CivicWeft/' + name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, data, compress_type=ZIP_DEFLATED)
        write('README.md', GUIDE)
        write('requirements.txt', mcp + '\n')
        for name in sorted(FILES):
            src = ROOT / name
            if src.resolve() != src or not src.is_file():
                raise ValueError(name)
            write(name, src.read_bytes())
    digest = sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix('.zip.sha256').write_text(f'{digest}  {archive.name}\n')
    return archive


if __name__ == '__main__':
    print(build(ROOT / 'artifacts'))
