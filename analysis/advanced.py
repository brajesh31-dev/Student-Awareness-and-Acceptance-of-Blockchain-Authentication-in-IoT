"""Composite-score diagnostics and exploratory mediation; aggregate output only."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.stats import t
from survey import CONSTRUCTS, ITEMS, load_survey

PREDICTORS = ('SA', 'PEU', 'PSB')


def fit(x, y):
    x = np.column_stack((np.ones(len(y)), x))
    n, p = x.shape
    if n <= p or np.linalg.matrix_rank(x) != p:
        raise ValueError('Insufficient observations or rank-deficient regression')
    beta = np.linalg.lstsq(x, y, rcond=None)[0]
    residual = y - x @ beta
    sse = residual @ residual
    centered = y - y.mean()
    sst = centered @ centered
    if sst <= 0 or sse <= np.finfo(float).eps * sst:
        raise ValueError('Constant outcome or effectively perfect regression fit')
    se = np.sqrt(np.diag(np.linalg.inv(x.T @ x)) * sse / (n-p))
    critical = t.ppf(.975, n-p)
    return {'beta': beta, 'se': se, 'p': 2*t.sf(abs(beta/se), n-p),
            'low': beta-critical*se, 'high': beta+critical*se,
            'r2': float(1-sse/sst)}


def diagnostics(records):
    scores = np.array([[r[k] for k in CONSTRUCTS] for r in records], dtype=float)
    if len(scores) < 30 or np.any(scores.std(axis=0) == 0):
        raise ValueError('Advanced analysis requires at least 30 records and nonconstant constructs')
    blocks = {k: np.array([[r[i] for i in ITEMS[k]] for r in records], dtype=float) for k in CONSTRUCTS}
    within = {}
    item_total = {}
    for k, block in blocks.items():
        if np.any(block.std(axis=0) == 0):
            raise ValueError('Constant survey item; diagnostics undefined')
        corr = np.corrcoef(block, rowvar=False)
        within[k] = float(np.abs(corr[np.triu_indices(5, 1)]).mean())
        item_total[k] = {item: float(np.corrcoef(block[:,i], block.sum(axis=1)-block[:,i])[0,1]) for i,item in enumerate(ITEMS[k])}
    htmt = {}
    for i,k in enumerate(CONSTRUCTS):
        for other in CONSTRUCTS[i+1:]:
            denom = np.sqrt(within[k]*within[other])
            if denom == 0:
                raise ValueError('Zero within-construct association; HTMT undefined')
            cross = np.corrcoef(blocks[k].T, blocks[other].T)[:5,5:]
            htmt[f'{k}:{other}'] = float(np.abs(cross).mean()/denom)
    x = scores[:,:4]
    vif = {}
    for i,k in enumerate(CONSTRUCTS[:4]):
        r = fit(np.delete(x,i,axis=1), x[:,i])
        vif[k] = float(1/(1-r['r2']))
    return scores, {'corrected_item_total': item_total, 'htmt': htmt, 'vif': vif}


def analyze(records, draws=2000, seed=42):
    if draws < 100:
        raise ValueError('Use at least 100 bootstrap draws')
    scores, output = diagnostics(records)
    x, m, y = scores[:,:3], scores[:,3], scores[:,4]
    a, b, total = fit(x,m), fit(scores[:,:4],y), fit(x,y)
    def terms(result, names):
        return {k: {field: float(result[field][i]) for field in ('beta','se','p','low','high')} for i,k in enumerate(('intercept',*names))}
    output['regressions'] = {
        'usefulness': {'r2': a['r2'], 'terms': terms(a,PREDICTORS)},
        'acceptance': {'r2': b['r2'], 'terms': terms(b,CONSTRUCTS[:4])},
        'acceptance_without_mediator': {'r2': total['r2'], 'terms': terms(total,PREDICTORS)},
    }
    rng = np.random.default_rng(seed)
    samples = []
    for _ in range(draws):
        idx = rng.integers(0,len(scores),len(scores))
        try:
            ba = fit(x[idx],m[idx])['beta'][1:]
            bb = fit(scores[idx,:4],y[idx])['beta'][-1]
        except ValueError:
            continue
        samples.append(ba*bb)
    if len(samples) < .95*draws:
        raise ValueError('Too many degenerate bootstrap samples')
    limits = np.percentile(samples,[2.5,97.5],axis=0)
    output['indirect'] = {k: {'estimate': float(a['beta'][i+1]*b['beta'][-1]), 'low': float(limits[0,i]), 'high': float(limits[1,i])} for i,k in enumerate(PREDICTORS)}
    output.update(n=len(scores), bootstrap_requested=draws, bootstrap_valid=len(samples), seed=seed,
                  method='Exploratory unstandardized composite-score OLS, row bootstrap percentile 95% intervals; not latent SEM or causal estimates')
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--draws', type=int, default=2000)
    args = parser.parse_args()
    report = analyze(load_survey(args.csv), args.draws)
    with args.output.open('x', encoding='utf-8') as handle:
        json.dump(report, handle, indent=2, allow_nan=False)
        handle.write('\n')


if __name__ == '__main__':
    main()
