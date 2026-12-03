"""Six clones learn one-shot timing from their own outcomes and optional peer reports."""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
CHECKPOINTS = [0,1,2,4,8,16,32,64,128]
ARMS = ["private","shared","shuffled"]
MEMBERS = 6


class Member:
    def __init__(self, n):
        self.count = np.zeros((n,2), dtype=int)
        self.wins = np.zeros((n,2), dtype=int)

    def remember(self, observations, actions, outcomes):
        np.add.at(self.count,(observations,actions),1)
        np.add.at(self.wins,(observations,actions),outcomes)

    def choose(self, neighbors, coins):
        # Entries are ordered solely by Euclidean distance of the observed eight coordinates.
        # Repeated observations at a boundary distance share the final neighbor weight equally.
        counts = self.count[neighbors]
        remaining = 5 - (counts.cumsum(axis=1)-counts)
        used = np.minimum(counts,np.maximum(remaining,0))
        wins = self.wins[neighbors]/np.maximum(counts,1)
        score = (1+(used*wins).sum(axis=1))/(2+used.sum(axis=1))
        return np.where(score[:,0]==score[:,1],coins,score[:,1]>score[:,0]).astype(int)


def neighbor_order(query, examples):
    distance = ((query[:,None,:]-examples[None,:,:])**2).sum(axis=2)
    return np.argsort(distance,axis=1,kind="stable")


def draws(seed, ntrain, ntest, synchronized):
    rng = np.random.default_rng(seed)
    shape = (128,1 if synchronized else MEMBERS)
    def expand(arr):
        return np.repeat(arr,MEMBERS,axis=1) if synchronized else arr
    cases = expand(rng.integers(ntrain,size=shape))
    explore = expand(rng.random(shape))
    actions = expand(rng.integers(2,size=shape))
    ties = expand(rng.integers(2,size=shape))
    test_ties = rng.integers(2,size=(MEMBERS,ntest))
    return cases,explore,actions,ties,test_ties


def encounter(member, arm, seat, cases, acts, outcomes):
    member.remember(cases[seat:seat+1],acts[seat:seat+1],outcomes[seat:seat+1])
    if arm=="private":
        return
    peers = np.array([i for i in range(MEMBERS) if i != seat])
    context = cases[peers]
    if arm=="shuffled":
        context = np.roll(context,1)
    member.remember(context,acts[peers],outcomes[peers])


def simulate(arm, seed, train_rank, test_rank, truth, synchronized=False):
    members = [Member(len(truth)) for _ in range(MEMBERS)]
    cases,explore,random_acts,ties,test_ties = draws(seed,len(truth),len(test_rank),synchronized)
    decisions = np.zeros_like(cases)
    earned = np.zeros_like(cases)
    policies=[]
    for t in range(129):
        if t in CHECKPOINTS:
            policies.append([m.choose(test_rank,test_ties[i]) for i,m in enumerate(members)])
        if t==128:
            break
        acts = np.array([m.choose(train_rank[cases[t,i]:cases[t,i]+1],ties[t,i])[0]
                         for i,m in enumerate(members)])
        epsilon = max(.08,.40/np.sqrt(1+(t+1)/8))
        acts = np.where(explore[t]<epsilon,random_acts[t],acts)
        outcomes = truth[cases[t],acts]
        decisions[t],earned[t] = acts,outcomes
        if synchronized:
            assert len(set(acts))==len(set(outcomes))==1
        for i,m in enumerate(members):
            encounter(m,arm,i,cases[t],acts,outcomes)
    return np.asarray(policies),cases,decisions,earned


def main():
    cases=json.loads((ROOT/"physics.json").read_text())["cases"]
    train,test=([c for c in cases if c["split"]==s] for s in ("train","test"))
    x,y=(np.array([c["observation"] for c in group]) for group in (train,test))
    train_rank,test_rank=neighbor_order(x,x),neighbor_order(y,x)
    truth=np.array([c["final_means"][:2] for c in train])>.5
    policies, assignments, acts, outcomes = [],[],[],[]
    for arm in ARMS:
        runs=[simulate(arm,s,train_rank,test_rank,truth) for s in range(41000,41024)]
        p,c,a,o=map(np.array,zip(*runs))
        policies.append(p); assignments.append(c); acts.append(a); outcomes.append(o)
    sync=simulate("shared",41000,train_rank,test_rank,truth,synchronized=True)
    assert np.array_equal(assignments[0],assignments[1]) and np.array_equal(assignments[1],assignments[2])
    np.savez_compressed(ROOT/"room_receipts.npz",arms=ARMS,seeds=np.arange(41000,41024),
        checkpoints=CHECKPOINTS,test_actions=np.asarray(policies,dtype=np.uint8),
        train_cases=np.asarray(assignments,dtype=np.uint8),train_actions=np.asarray(acts,dtype=np.uint8),
        train_outcomes=np.asarray(outcomes,dtype=np.uint8),sync_cases=sync[1],sync_actions=sync[2],
        sync_outcomes=sync[3])
    print("24 matched room seeds per arm; 128 rounds; six members; synchronized control passed.")


if __name__=="__main__":
    main()
