"""Generate Windows code from the two supported Japanese Chinese-patched ISOs."""
import hashlib
from pathlib import Path
import struct
import subprocess
import sys

from iso_extract import read_dir, SECTOR


ROOT = Path(__file__).resolve().parent.parent
BOOT_FILES = (
    ('SLPM_659.76', '959b6a62063af362f35679e467f7600c0bc8a622dcb1400cc5909f4983707978'),
    ('SLPM_659.77', '0f0728090a32aad3b639eac66faf5c1a4b72edc76dbba80d895269a2a803de7a'),
)


def extract(iso, number):
    boot, digest = BOOT_FILES[number - 1]
    target = ROOT / 'extracted' / f'jp-zh-disc{number}'
    with iso.open('rb') as f:
        f.seek(16 * SECTOR)
        pvd = f.read(SECTOR)
        if pvd[1:6] != b'CD001':
            raise ValueError(f'{iso}: expected an ISO9660 image')
        lba = struct.unpack_from('<I', pvd, 158)[0]
        size = struct.unpack_from('<I', pvd, 166)[0]
        entries = {name: (lba, size) for name, lba, size, directory in read_dir(f, lba, size) if not directory}

        def read(name):
            lba, size = entries[name]
            f.seek(lba * SECTOR)
            data = f.read(size)
            if len(data) != size:
                raise ValueError(f'{iso}: truncated {name}')
            return data

        elf = read('/' + boot)
        if hashlib.sha256(elf).hexdigest() != digest:
            raise ValueError(f'{iso}: unsupported revision of {boot}')
        target.mkdir(parents=True, exist_ok=True)
        (target / boot).write_bytes(elf)
        if number == 1:
            (target / 'BTL').mkdir(exist_ok=True)
            files = ['/FIELD.BIN', '/BATTLE.BIN', '/FLIGHT.BIN', '/GS_IOP.IRX']
            files.extend(name for name in entries if name.startswith('/BTL/'))
            for name in files:
                (target / name.lstrip('/')).write_bytes(read(name))
    return target


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Usage: python tools/prepare_jp_zh.py <disc1.iso> <disc2.iso>')
    try:
        disc1, disc2 = (extract(Path(path), n) for n, path in enumerate(sys.argv[1:], 1))
    except (KeyError, OSError, ValueError) as exc:
        sys.exit(f'Cannot extract supported JP-ZH discs: {exc}')
    out = ROOT / 'generated' / 'jp-zh'
    subprocess.run([sys.executable, ROOT / 'tools/gen_all.py', disc1, out, disc2], check=True)
    subprocess.run([sys.executable, ROOT / 'tools/iop_recomp.py', disc1 / 'GS_IOP.IRX',
                    '0x00040000', out / 'iop', 'gsiop'], check=True)
