"""The score math, given Jev's 65 answers for one person. Peer points and the hand-placed caps in METHOD.md are added after this.

    python3 scoring.py answers.json    # {"builds_now": 0.93, "writes_code": 0.4, ...}
"""
import json, sys

Q = json.load(open(__file__.rsplit('/', 1)[0] + '/questions/questions.json' if '/' in __file__ else 'questions/questions.json'))['scored']
SECTIONS = {s: [q['id'] for q in Q if q['section'] == s] for s in ('role', 'funnel', 'technical', 'ships')}
PENALTY = [q['id'] for q in Q if q['section'] == 'penalty']


def score(a):
    """Each section is worth 25 points: the average of its answers. Penalties take off up to 25 between them.
    The total is then scaled by builds_now, from half (clearly doesn't build today) to all of it (clearly does)."""
    g = lambda k: float(a.get(k) or 0)
    parts = {s: 25 * sum(g(k) for k in ks) / len(ks) for s, ks in SECTIONS.items()}
    parts['penalty'] = -25 * sum(g(k) for k in PENALTY) / len(PENALTY)
    total = sum(parts.values()) * (0.5 + 0.5 * g('builds_now'))
    return round(total, 2), {k: round(v, 1) for k, v in parts.items()}


def grade(rank, ranked):
    """A is the top 5%, B up to 20%, C up to 50%, D the rest."""
    p = rank / ranked
    return 'A' if p <= .05 else 'B' if p <= .20 else 'C' if p <= .50 else 'D'


if __name__ == '__main__':
    total, parts = score(json.load(open(sys.argv[1])))
    print(f'profile score {total} of 100', parts)
