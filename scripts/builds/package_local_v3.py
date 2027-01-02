"""Package an external Windows Lugormod v3 build for local DevMap sessions."""
import argparse
from pathlib import Path
import struct
from zipfile import ZipFile, ZIP_DEFLATED


def package(dll, output):
    data = dll.read_bytes()
    if data[:2] != b'MZ':
        raise ValueError('Expected a Windows game DLL')
    pe = struct.unpack_from('<I', data, 60)[0]
    sig, machine = struct.unpack_from('<4sH', data, pe)
    flags = struct.unpack_from('<H', data, pe + 22)[0]
    arch = {0x14c: 'x86', 0x8664: 'x86_64'}.get(machine)
    if (sig != b'PE\0\0' or not arch or not flags & 0x2000 or
            b'vmMain\0' not in data or b'dllEntry\0' not in data or b'Lugormod' not in data):
        raise ValueError('Expected an x86 or x64 Lugormod legacy game module')
    output.mkdir(parents=True, exist_ok=True)
    name = f'jampgame{arch}.dll'
    archive = output / f'lmd-local-v3-{arch}.pk3'
    with ZipFile(archive, 'w', compression=ZIP_DEFLATED) as z:
        z.writestr(name, data)
    with ZipFile(archive) as z:
        if z.namelist() != [name] or z.read(name) != data:
            raise ValueError('Local module verification failed')
    return archive


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dll', type=Path, help='Trusted v3 server build for the client architecture')
    parser.add_argument('output', type=Path, help='Separate local mod staging directory')
    args = parser.parse_args()
    print(package(args.dll, args.output))
