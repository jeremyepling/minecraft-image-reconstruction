"""Decode pinned cached DeepLSD fields using the official NumPy operations and PyTLSD."""
import argparse
import ast
import gzip
import hashlib
import json
import time
import zipfile
from pathlib import Path

import cv2
import numpy as np
import pytlsd


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def official_decoder(archive):
    # The inference class also imports Torch. These upstream functions only need
    # NumPy, OpenCV, and the PyTLSD binding when consuming already computed fields.
    if digest(archive) != 'd36f07100678d88b690e403e5dc23af4f80fa995f76139824bcf539b4af97c7e':
        raise ValueError('Unexpected DeepLSD source archive')
    names = {'compute_image_grad', 'preprocess_angle', 'align_with_grad_angle',
             'sample_along_line', 'get_line_orientation', 'filter_outlier_lines',
             'bilinear_interpolate_numpy', 'nn_interpolate_numpy', 'detect_afm_lines'}
    namespace = {'np': np, 'cv2': cv2, 'lsd': pytlsd.lsd}
    with zipfile.ZipFile(archive) as z:
        for filename in ['deeplsd/utils/tensor.py', 'deeplsd/geometry/line_utils.py',
                         'deeplsd/models/deeplsd_inference.py']:
            tree = ast.parse(z.read(filename).decode().replace('\r', ''))
            functions = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name in names]
            exec(compile(ast.Module(functions, type_ignores=[]), filename, 'exec'), namespace)
    return namespace['detect_afm_lines']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('models', 'fixtures', 'extra_fields', 'out'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    root = args.models / 'deeplsd-megadepth'
    detect = official_decoder(root / 'source-f7d9d6258c0c.zip')
    cached = root / 'front100-pilot-noon'
    cached_rows = json.loads((cached / 'manifest.json').read_text())['cases']
    fields = {row['id']: (cached, row) for row in cached_rows}
    extra = json.loads((args.extra_fields / 'manifest.json').read_text())['fields']
    fields.update({key: (args.extra_fields, val) for key, val in extra.items()})
    cv2.setNumThreads(1)
    rows = []
    args.out.mkdir(parents=True, exist_ok=True)
    for case in json.loads(args.fixtures.read_text())['cases']:
        key = case['id']
        if key not in fields:
            continue
        base, meta = fields[key]
        source = Path(case['variants']['original']['image'])
        src_hash = digest(source)
        field = base / (key + '.npz')
        if src_hash != meta['source_sha256'] or digest(field) != meta['sha256']:
            raise ValueError(key)
        gray = cv2.imread(str(source), cv2.IMREAD_GRAYSCALE)
        with np.load(field) as data:
            df, angle = [data[k].astype(np.float32) for k in ('distance', 'angle')]
        start = time.perf_counter()
        lines = detect(None, gray, df, angle, filtering='normal', merge=False,
                       grad_thresh=3, grad_nfa=True)
        # Upstream reports centers with the first pixel at zero, native corner
        # geometry uses the top-left edge at zero.
        target = args.out / (key + '.npz')
        np.savez_compressed(target, xy=(lines + .5).astype(np.float32))
        rows.append(dict(id=key, source_sha256=src_hash, field_sha256=meta['sha256'],
                         sha256=digest(target), segments=len(lines), seconds=time.perf_counter()-start))
        print(key, len(lines), flush=True)
    (args.out / 'manifest.json').write_text(json.dumps(dict(
        pytlsd_revision='21381ca4c5c8da297ef44ce07dda115075c5a648', pytlsd_binary_sha256=digest(Path(pytlsd.__file__)),
        deeplsd_archive_sha256=digest(root/'source-f7d9d6258c0c.zip'), cases=rows), indent=2))


if __name__ == '__main__':
    main()
