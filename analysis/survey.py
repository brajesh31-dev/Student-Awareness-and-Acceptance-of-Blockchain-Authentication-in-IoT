"""Validate local survey records and export aggregate statistics only."""
import argparse
import csv
import json
import math
import statistics as st
from pathlib import Path

CONSTRUCTS = ('SA', 'PEU', 'PSB', 'PU', 'ACC')
BACKGROUND = ('Age', 'Gender', 'Level of Study', 'Academic Program',
              'Year of Study', 'Blockchain Knowledge', 'Understanding of IoT')
ITEMS = {k: tuple(f'{k}{i}' for i in range(1, 6)) for k in CONSTRUCTS}
FIELDS = (*BACKGROUND, *(x for k in CONSTRUCTS for x in ITEMS[k]), *CONSTRUCTS)
AGE_MAP = {'18?21': '18-21', '22?25': '22-25', '26?30': '26-30'}


def load_survey(path):
    records = []
    with Path(path).open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or len(reader.fieldnames) != len(FIELDS) or set(reader.fieldnames) != set(FIELDS):
            raise ValueError('Unexpected survey header; expected exactly 37 unique fields')
        for n, row in enumerate(reader, 2):
            if None in row or any(row[k] is None or not row[k].strip() for k in FIELDS):
                raise ValueError(f'Missing or extra fields on CSV line {n}')
            record = {k: row[k].strip() for k in BACKGROUND}
            record['Age'] = AGE_MAP.get(record['Age'], record['Age'])
            for construct, items in ITEMS.items():
                try:
                    values = [float(row[k]) for k in items]
                    stored = float(row[construct])
                except ValueError as exc:
                    raise ValueError(f'Invalid numeric score on CSV line {n}') from exc
                if any(not math.isfinite(v) or not v.is_integer() or not 1 <= v <= 5 for v in values):
                    raise ValueError(f'Invalid Likert response on CSV line {n}')
                score = st.mean(values)
                if not math.isfinite(stored) or not math.isclose(stored, score, rel_tol=0, abs_tol=1e-8):
                    raise ValueError(f'Stored construct score mismatch on CSV line {n}: {construct}')
                record.update(zip(items, map(int, values)))
                record[construct] = score
            records.append(record)
    if len(records) < 2:
        raise ValueError('At least two complete responses required')
    return records


def alpha(records, items):
    variances = [st.variance([row[k] for row in records]) for k in items]
    total_variance = st.variance([sum(row[k] for k in items) for row in records])
    if total_variance == 0:
        return None
    n = len(items)
    return n / (n - 1) * (1 - sum(variances) / total_variance)


def summarize(records):
    columns = {k: [row[k] for row in records] for k in CONSTRUCTS}
    summary = {}
    for k, values in columns.items():
        summary[k] = {'n': len(values), 'mean': st.mean(values),
                      'sd': st.stdev(values), 'median': st.median(values),
                      'cronbach_alpha': alpha(records, ITEMS[k])}
    correlations = {}
    for k, x in columns.items():
        correlations[k] = {}
        for other, y in columns.items():
            correlations[k][other] = st.correlation(x, y) if st.variance(x) and st.variance(y) else None
    return {'n': len(records), 'constructs': summary, 'pearson': correlations}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    parser.add_argument('--output', type=Path, required=True, help='New local aggregate JSON file')
    args = parser.parse_args()
    report = summarize(load_survey(args.csv))
    if args.output.resolve() == args.csv.resolve():
        parser.error('Output must not overwrite input')
    with args.output.open('x', encoding='utf-8') as handle:
        json.dump(report, handle, indent=2, allow_nan=False)
        handle.write('\n')
    print(f'Validated {report["n"]} complete responses; local aggregate report written.')


if __name__ == '__main__':
    main()
