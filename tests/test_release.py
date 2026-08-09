from __future__ import annotations

import hashlib
import json
from pathlib import Path

import joblib
import numpy as np

from chickennet.bundle import load_bundle, score_embedding
from chickennet.candidate import predict_candidate

ROOT = Path(__file__).resolve().parents[1]
HISTORY = ['chickennet-research-0.1.0-perch2']


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_inventory(root: Path) -> dict[str, str]:
    result = {}
    for line in (root / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        digest, name = line.split('  ', 1)
        result[name] = digest
    return result


def test_root_inventory_is_complete() -> None:
    inventory = parse_inventory(ROOT)
    actual = {
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob('*')
        if path.is_file()
        and '.git' not in path.parts
        and '__pycache__' not in path.parts
        and '.pytest_cache' not in path.parts
        and '.ruff_cache' not in path.parts
        and path != ROOT / 'SHA256SUMS'
    }
    assert set(inventory) == actual
    assert all(sha256(ROOT / name) == digest for name, digest in inventory.items())


def test_active_bundle_identity_and_feature_contract() -> None:
    bundle = load_bundle(ROOT / 'bundle')
    assert bundle.bundle_id == 'd81cd5aee82176065f79abe4ae19db69f5c52c0ca4818d43fd981bf7781dcc41'
    assert bundle.class_name == 'chicken_vocalization_present'
    assert bundle.threshold == 0.9999
    assert bundle.feature_dimension == 1536
    assert bundle.metadata['perch_model_tree_sha256'] == '3fb2d54b3e34534f1130052b25737e54bbb5ebfd340ec040d4510772b64c81ff'
    raw, score = score_embedding(bundle, np.zeros(1536, dtype=np.float64))
    assert np.isfinite([raw, score]).all()


def test_repository_boundary_and_cards() -> None:
    metadata = json.loads((ROOT / 'REPOSITORY.json').read_text(encoding='utf-8'))
    mirror = json.loads((ROOT / 'HUB_MIRROR.json').read_text(encoding='utf-8'))
    assert metadata['canonical_repository'] == 'https://github.com/vortexpjeff/chickennet'
    assert metadata['feature_backbone'] == 'Google Perch 2'
    assert metadata['feature_dimension'] == 1536
    assert metadata['birdnet_relationship'] == 'separate_not_feature_source'
    assert mirror['hub_repository'] == 'TheVortexProject/chickennet-research-0.2.0-perch2'
    assert mirror['hub_commit'] == '4f2c938bb7bbf157e6b11445ddff936d400745f7'
    assert mirror['verified_bundle_id'] == 'd81cd5aee82176065f79abe4ae19db69f5c52c0ca4818d43fd981bf7781dcc41'
    assert mirror['hub_readme_sha256'] == '58255a6f542f6bddb37ee67dcb28e9c61c7b14c209932795c41178c4f4b6861a'
    assert sha256(ROOT / 'README.md') == mirror['hub_readme_sha256']
    assert (ROOT / 'README.md').read_bytes() == (ROOT / 'MODEL_CARD.md').read_bytes()
    text = '\n'.join(
        path.read_text(encoding='utf-8')
        for path in ROOT.rglob('*')
        if path.is_file()
        and 'tests' not in path.parts
        and path.suffix in {'.md', '.json', '.toml', '.py'}
    ).lower()
    assert 'birdnet embedding' not in text
    assert 'trained on birdnet' not in text
    assert 'perch 2' in text


def test_historical_release_inventories_and_joblibs() -> None:
    for release in HISTORY:
        root = ROOT / 'history' / release
        inventory = parse_inventory(root)
        actual = {
            path.relative_to(root).as_posix()
            for path in root.rglob('*')
            if path.is_file() and path != root / 'SHA256SUMS'
        }
        assert set(inventory) == actual
        assert all(sha256(root / name) == digest for name, digest in inventory.items())
        artifact = next(root.glob('*.joblib'))
        package = joblib.load(artifact)
        scores = predict_candidate(package, np.zeros((1, 1536), dtype=np.float64))
        assert len(scores) == 1
        assert all(np.isfinite(value) for value in scores[0].values())


def test_public_payload_contains_no_private_paths_or_coordinates() -> None:
    forbidden = ('/home/jvortex', '/mnt/c/users/jeffrey', '35.856548', '-83.374437', 'pine hollow')
    for path in ROOT.rglob('*'):
        if (
            not path.is_file()
            or 'tests' in path.parts
            or path.suffix not in {'.md', '.json', '.toml', '.py'}
        ):
            continue
        text = path.read_text(encoding='utf-8').lower()
        assert not any(token in text for token in forbidden), path
