"""Run with the bundled cad-runtime/python.exe; temporary models stay local."""
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

converter = Path(__file__).resolve().parents[1] / 'src' / 'ConvertMesh.py'
with tempfile.TemporaryDirectory(prefix='3DSTL-obj-test-') as folder:
    root = Path(folder)
    cases = {
        'negative.obj': ('v 0 0 0\nv 1 0 0\nv 1 1 0\nv 0 1 0\nf -4 -3 -2 -1\n', 2),
        'missing-material.obj': ('mtllib missing.mtl\nv 0 0 0\nv 1 0 0\nv 0 1 0\nusemtl absent\nf 1 2 3\n', 1),
        'relative-interleaved.obj': ('v 0 0 0\nv 1 0 0\nv 0 1 0\nf -3/1/1 -2/2/1 -1/3/1 # triangle\nv 9 9 9\n', 1),
    }
    for name, (content, count) in cases.items():
        source = root / name
        source.write_text(content)
        output = source.with_suffix('.stl')
        subprocess.run([sys.executable, str(converter), str(source), str(output)], check=True)
        with output.open('rb') as stream:
            stream.seek(80)
            assert struct.unpack('<I', stream.read(4))[0] == count
        assert output.stat().st_size == 84 + 50 * count
        if name == 'relative-interleaved.obj':
            record = output.read_bytes()[84:134]
            assert struct.unpack('<12fH', record)[3:12] == (0,0,0,1,0,0,0,1,0)
        print('PASS', name)
    for invalid in ('0 2 3', '1 2 4', '-4 -2 -1'):
        source = root / 'invalid.obj'
        source.write_text('v 0 0 0\nv 1 0 0\nv 0 1 0\nf ' + invalid + '\n')
        result = subprocess.run([sys.executable, str(converter), str(source), str(source.with_suffix('.stl'))], capture_output=True)
        assert result.returncode != 0, invalid
    print('PASS invalid OBJ indices rejected')
    source = root / 'large.obj'
    with source.open('w') as stream:
        stream.write('v 0 0 0\nv 1 0 0\nv 0 1 0\n')
        for _ in range(1500001):
            stream.write('f 1 2 3\n')
    output = root / 'large.stl'
    subprocess.run([sys.executable, str(converter), str(source), str(output)], check=True, timeout=150)
    with output.open('rb') as stream:
        stream.seek(80)
        assert struct.unpack('<I', stream.read(4))[0] == 1500001
    assert output.stat().st_size == 84 + 50 * 1500001
    print('PASS OBJ over 1.5 million triangles is exported completely')
