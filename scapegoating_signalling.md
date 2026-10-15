# Scapegoating as a Spence Signalling Game with Forward Induction

## 1. Idea

After a public failure, a leader can **blame and punish a subordinate** (fire them,
open a disciplinary case, publicly name them). The punishment itself does nothing to
fix the failure — like Spence's education, it is *unproductive*. It matters only
because of what it signals: whether the leader was responsible for the failure.

The signal works if scapegoating is cheaper for an innocent leader than for a guilty
one. Blaming someone else is risky when the blame is false: the scapegoat fights
back, an inquiry digs, documents leak. Forward induction (the Cho–Kreps Intuitive
Criterion) then picks out exactly how much sacrifice the audience requires.

---

## 2. The game

**Players.** A Leader (sender) and an Audience (receiver: board, voters, market).

**Types.** Nature draws the leader's type θ ∈ {I, G}:
- I = *innocent*: the failure came from outside shocks or from subordinates.
- G = *guilty*: the failure came from the leader's own decisions.

The prior is Pr(θ = I) = π ∈ (0,1). The leader knows θ; the audience does not.

**Timing.**
1. Nature draws θ. A failure is observed whatever θ is.
2. The leader picks a scapegoating intensity s ≥ 0 (s = 0 means no one is blamed;
   larger s means a more senior or public target and a harsher penalty).
3. The audience sees s, updates its belief to μ(s) = Pr(I | s), and picks a reward
   r ∈ [0,1] (retention probability, bonus or vote share).
4. Later, *after* r is fixed (a delayed inquiry, a memoir, a court case), the truth
   behind a false blame can come out.

**Audience payoff.** −(r − 1{θ = I})². The audience wants to keep innocent leaders,
so its best response is **r = μ(s)**. This plays the role of Spence's competitive wage.

**Leader payoff.**

    U(s, μ, θ) = B·μ − c_θ·s

B > 0 is the value of being seen as innocent. The marginal cost of scapegoating
c_θ is built from two parts:

| Part | Innocent (I) | Guilty (G) |
|---|---|---|
| Organisational cost k (losing a useful subordinate, lower morale, legal fees) | k | k |
| Exposure: each unit of false blame is uncovered with probability λ and brings penalty D | 0 | λD |
| **Marginal cost c_θ** | **c_I = k** | **c_G = k + λD** |

**Single crossing.** c_G > c_I, so the guilty leader's indifference curves in
(s, μ) space are steeper. To get the same gain in reputation, the guilty leader
must give up more. (This needs λD > 0: some chance that a false scapegoat is found
out.)

A third party is hurt but has no move: the **scapegoat**, who loses h·s.

---

## 3. Perfect Bayesian equilibria

### 3a. Separating equilibria
A guilty leader who is identified gets μ = 0, so it chooses s_G = 0. The innocent
leader chooses some s* > 0 and gets μ = 1.

- IC(G): 0 ≥ B − c_G s* ⟹ s* ≥ B / c_G
- IC(I): B − c_I s* ≥ 0 ⟹ s* ≤ B / c_I

This gives a **continuum of separating PBE**, with s* ∈ [B/c_G, B/c_I]. Off-path
beliefs are μ(s) = 0 for s ∉ {0, s*}. The interval is non-empty because c_I < c_G.

### 3b. Pooling equilibria
Both types choose s^p, so μ(s^p) = π, with pessimistic beliefs μ(s) = 0 off the
path. Each type must prefer pooling to its best deviation (s = 0, with μ = 0):

    Bπ − c_θ s^p ≥ 0 for θ = G, I ⟹ s^p ∈ [0, Bπ / c_G]

Pooling at **s^p = 0** ("nobody is blamed") is always a PBE.

### 3c. Partially pooling (hybrid) equilibria
These can also be built. Like the pooling equilibria, they fail the test below.

PBE therefore pins down very little. Forward induction narrows it.

---

## 4. Forward induction: the Intuitive Criterion

**Test (Cho & Kreps 1987).** Take an equilibrium where type θ gets payoff U*_θ. An
off-path signal s′ is *equilibrium-dominated* for θ if

    max over μ ∈ [0,1] of U(s′, μ, θ) < U*_θ,

meaning even the best possible belief cannot make s′ worth it for θ. After seeing s′,
beliefs must put zero weight on types for whom s′ is equilibrium-dominated. The
equilibrium fails if some other type then strictly gains by deviating to s′.

The forward-induction argument, as the audience would put it: *"A guilty leader
would never sack a minister this senior, even if it bought them a perfect
reputation. So whoever did it must be innocent."*

### 4a. Removing the inefficient separating equilibria
Take a separating equilibrium with s* > B/c_G. Pick any s′ ∈ (B/c_G, s*).
- For G: B − c_G s′ < 0 = U*_G, so s′ is dominated for G and μ(s′) = 1.
- For I: B − c_I s′ > B − c_I s* = U*_I, so I deviates.

Every separating equilibrium except the cheapest one fails.

### 4b. Removing every pooling equilibrium
Take pooling at s^p with payoffs U*_θ = Bπ − c_θ s^p. A deviation to s′ is
- dominated for G if B − c_G s′ < Bπ − c_G s^p, i.e. s′ > s^p + B(1−π)/c_G;
- profitable for I (when μ = 1) if B − c_I s′ > Bπ − c_I s^p, i.e. s′ < s^p + B(1−π)/c_I.

Because c_I < c_G, the window

    s′ ∈ ( s^p + B(1−π)/c_G , s^p + B(1−π)/c_I )

is non-empty **for every π < 1**. Every pooling equilibrium fails, including
"nobody is blamed". The same argument removes hybrid equilibria.

### 4c. Result

> **Proposition.** The unique PBE that survives the Intuitive Criterion is the
> *Riley (least-cost) separating equilibrium*:
>
>     s_G = 0,   s_I* = B / c_G = B / (k + λD),   μ(0) = 0,   μ(s_I*) = 1.

Guilty leaders accept the blame and innocent leaders sacrifice a scapegoat. The
sacrifice is set so that a guilty leader is exactly indifferent about copying it.

---

## 5. What the model says

1. **The scapegoater is the innocent leader.** This reverses the usual story. With
   single crossing as above, the leader who blames others is the one who was *not*
   at fault. The guilty leader keeps quiet, because false blame is too likely to
   come out. The sacrifice is believed *because* only the innocent can afford it.

2. **The scapegoat's punishment is set by how much the guilty would gain by
   faking.** s* = B/c_G does not depend on c_I or on the scapegoat's actual fault.
   The audience asks for "enough blood that a guilty leader wouldn't fake it".

3. **Accountability institutions reduce scapegoating.** ∂s*/∂λ < 0 and
   ∂s*/∂D < 0. A free press, independent inquiries (higher λ) and stiffer
   penalties for cover-ups (higher D) make false blame more expensive for the
   guilty. That separates the types with a smaller sacrifice. Higher stakes B
   (close elections, large bonuses) increase scapegoating.

4. **The scapegoat trap.** s* does not depend on the prior π. Compare outcomes:

   | | Riley (forward induction) | Pool at s = 0 |
   |---|---|---|
   | Innocent leader | B(1 − c_I/c_G) | Bπ |
   | Guilty leader | 0 | Bπ |
   | Scapegoat | −h·s* (with prob. π) | 0 |

   When π > 1 − c_I/c_G = λD/(k + λD), **both leader types and the scapegoat**
   would be better off if nobody were blamed. Yet forward induction rules that
   outcome out. A single innocent leader can always break the "no blame" norm,
   because only an innocent leader would deviate. In organisations where most
   leaders are competent, ritual sacrifice is the outcome that forward induction
   enforces, and it is Pareto-dominated. Expected deadweight loss:
   π(k + h)·B/c_G.

5. **Robustness of the selection.** The trap depends on the Intuitive Criterion.
   Refinements that let a whole coalition of types defect together, such as
   *undefeated equilibrium* (Mailath, Okuno-Fujiwara & Postlewaite 1993), keep
   pooling at s = 0 when π is high, because all types prefer it. Which refinement
   fits is an empirical question. It amounts to asking whether audiences reason
   "who could gain from this deviation?" or "which equilibrium would everyone
   prefer?".

---

## 6. Worked example

B = 10, k = 1, λD = 4 ⟹ c_I = 1, c_G = 5.

- Separating PBE: s* ∈ [2, 10]. Pooling PBE: s^p ∈ [0, 2π].
- Intuitive Criterion ⟹ **s* = 2**. Innocent leader gets 8; guilty leader gets 0.
- With π = 0.9, pooling at 0 gives both types 9. It fails the test through the
  window s′ ∈ (0.2, 1). For example, at s′ = 0.5 a guilty leader would get
  10 − 2.5 = 7.5 < 9, so it would never deviate. An innocent leader gets
  10 − 0.5 = 9.5 > 9 and deviates.
- Trap threshold: π > 4/5. At π = 0.9 every leader would prefer the "no blame" norm.

`scapegoat_check.py` checks these numbers by brute force.

---

## 7. Extension: continuous types and D1

Let guilt be a matter of degree, with θ ∈ [θ_lo, θ_hi] (θ = the leader's share of
innocence), reward r = E[θ | s], and cost c(θ)·s with c′(θ) < 0. The D1 criterion
(the continuous-type version of forward induction) picks out the unique fully
separating equilibrium. In it, local incentive compatibility gives
B·(dθ̂/ds) = c(θ)·s′(θ), with θ̂(s(θ)) = θ, and s(θ_lo) = 0:

    s(θ) = ∫_{θ_lo}^{θ} B / c(t) dt.

Scapegoating rises with innocence. Its slope at each type is set by that type's own
cost of faking.

---

## 8. Mapping to Spence (1973)

| Spence | Scapegoating |
|---|---|
| Worker | Leader |
| Productivity type | Innocent vs guilty |
| Education (unproductive) | Intensity of blame/punishment of a subordinate |
| Cost lower for high type | False blame risks exposure (λD) |
| Employer wage = E[type] | Retention or vote share = Pr(innocent) |
| Riley outcome under IC | Minimal sacrifice that deters guilty mimicry |
| Over-education when π is high | **Scapegoat trap** |

References: Spence (1973) *QJE*; Cho & Kreps (1987) *QJE*; Banks & Sobel (1987)
*Econometrica*; Mailath, Okuno-Fujiwara & Postlewaite (1993) *JET*; Girard (1986)
*The Scapegoat*.
