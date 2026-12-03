"""13b_global_bh.py: X13-7 (post hoc, display only). One BH across all eligible prompt-13 main rows.

Usage (project root): python3 code/python/13b_global_bh.py <date>
Eligible: role == main, status == ok; not display, F13-F-LP or F13-G families; not flagged insufficient_support (X13-5).
Writes results/<date>/final_tests/f13_global_bh.csv (all eligible rows, global q, pass flag) and prints the pass list.
"""
import sys, pandas as pd
from statsmodels.stats.multitest import multipletests
O = f'results/{sys.argv[1]}/final_tests/'
R = pd.concat([pd.read_csv(O + f'f13{x}_results.csv') for x in 'abcdef'], ignore_index=True)
q = pd.read_csv(O + 'f13h_quantile.csv'); q = q.assign(test=q.ai + ' tau ' + q.tau.astype(str), outcome='d ln(wind+solar gen)', estimator='qreg', role=q.spec.where(q.spec != 'lag', 'main'))
R = pd.concat([R, q], ignore_index=True)
base = R[(R.role == 'main') & (R.status == 'ok') & ~R.family.str.contains('display') & (R.family != 'F13-F-LP') & ~R.family.str.startswith('F13-G')].copy()
def bh(d):
    d = d.copy(); d['q_global'] = multipletests(d.pval, method='fdr_bh')[1]
    d['pass_global'] = (d.q_global < 0.10) & (d.lead_rule_pass == True); return d
pre = bh(base)                                                   # as the audit counted, before X13-5
post = bh(base[base.insufficient_support != True])               # X13-7 view
print(f'before X13-5: {int(pre.pass_global.sum())} of {len(pre)} pass global BH + lead rule')
print(pre[pre.pass_global][['family', 'test', 'ai', 'estimate', 'pval', 'q_global']].round(4).to_string(index=False))
print(f'\nafter X13-5: {int(post.pass_global.sum())} of {len(post)}')
print(post[post.pass_global][['family', 'test', 'ai', 'estimate', 'pval', 'q_global', 'lead_est', 'lead_p']].round(4).to_string(index=False))
out = post[['family', 'test', 'ai', 'outcome', 'estimator', 'estimate', 'ci_lo', 'ci_hi', 'pval', 'qval', 'q_global', 'lead_est', 'lead_p', 'lead_rule_pass', 'pass_global', 'N', 'n_states', 'method']]
out = out.assign(note='post hoc (13b) X13-7: display only, not a decision rule; family findings unchanged')
out.to_csv(O + 'f13_global_bh.csv', index=False)
pd.DataFrame({'view': ['before X13-5 (audit count)', 'after X13-5'], 'eligible': [len(pre), len(post)], 'pass': [int(pre.pass_global.sum()), int(post.pass_global.sum())]}).to_csv(O + 'f13_global_bh_counts.csv', index=False)
