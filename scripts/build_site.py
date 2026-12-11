"""Build a static showcase using an explicit allowlist of public aggregate inputs."""
import csv
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
NAMES = ('descriptive_statistics','pearson_correlation','validity_diagnostics','vif','mediation_ols')


def main():
    target = ROOT / 'dist'
    target.mkdir(exist_ok=False)
    data = {}
    for name in NAMES:
        with (ROOT/'data'/'aggregate'/f'{name}.csv').open(encoding='utf-8', newline='') as f:
            data[name] = list(csv.DictReader(f))
        if not data[name]:
            raise ValueError(f'Empty aggregate: {name}')
    for name in ('index.html','styles.css','app.js'):
        shutil.copyfile(ROOT/'site'/name, target/name)
    (target/'aggregate.json').write_text(json.dumps(data, indent=2)+'\n', encoding='utf-8')
    (target/'.nojekyll').touch()
    print('Static showcase built from five allowlisted aggregate CSVs.')


if __name__ == '__main__':
    main()
