<!-- Use fenced math blocks for display equations and `math:...` for inline LaTeX.
Keep h2 titles matched to the page's sections list for stable anchors.
Replace fenced figure blocks with approved image assets and captions.
Mathematical changes and unresolved checks: docs/pokemon-article-review.txt. -->

## Introduction and Key Findings

Pokémon TCG: 30th Celebration is a speciality set celebrating the game’s 30th anniversary. With booster packs of the set being relatively expensive, I thought it would be interesting to investigate a simple question:

**How many packs would I have to open to complete a master set?**

A *master set* contains every unique card in that particular set. For Pokémon's 30th Celebration, there are 199 cards in the set, including the three coveted RGB Mews. I've had to exclude these three cards from my investigation, as I could not find sufficiently reliable pull-rate information to model them confidently - they are that rare! This leaves us with a collection goal of **196 cards**.

```cards
classic-comparison
```

One assumption I was particularly interested in was whether specific cards within the same rarity are equally likely to be pulled. For example, if I open a pack containing a Classic Collection card, is it equally likely to be the Gengar or Lugia? In a [Reddit analysis of 20,000 recorded pack openings](https://www.reddit.com/r/PokemonTCG/comments/1x4jr24/i_recorded_30th_pull_rates_on_20000_pack_openings/), u/Alive_Possible_1333 reports evidence suggesting this might not be the case. This gave me a reason to test how much nonuniform card probabilities could affect the number of packs needed to complete a master set.

I simulated two scenarios: one where all cards for a given rarity are equally likely to be drawn, and another where Classic Collection probabilities are estimated from the observed pull counts for all 30 cards in the Reddit appendix.

Under these assumptions, the following was found:
* Approximately 1,195 packs when cards within each rarity group are equally likely.
* Approximately 1,301 packs when Classic Collection probabilities follow those observed frequencies.
* An estimated increase of approximately 8.86% between the two models.

But what does *1,195 packs on average* actually mean for an individual master set collector? It certainly does not guarantee that opening 1,195 packs will yield you a master set. 

To investigate this, we can look at the **probability of completing the collection** after opening a given number of packs, to get an idea of the *spread* or *variance* in the number of packs required.

```plot
completion
Figure 1. Empirical probability of completing the 196-card collection after a given number of packs, from 2,000 simulations per model. The nonuniform model uses all 30 observed Classic Collection counts; its overall rarity probability remains 0.1015. All other inputs are unchanged, and both models exclude the three RGB Mews.
```

This graph attempts to display how the probability of us completing our 196-card master set increases with the number of packs opened, and how changing card probabilities themselves affect that likelihood.
This behaviour will be familiar to anyone who has ever tried to complete a master set: early packs add plenty of new cards, but progress gradually slows as duplicates accumulate. At the extreme end, the entire collection can be held up by only one card!

To understand this behaviour, I'll start with the classic coupon collector problem, apply it to the 30 Pikachu Rare cards in this set, and extend the mathematics to the entire collection.

## The Classical Coupon Collector Problem

The classical coupon collector problem gives us a useful starting point for framing this investigation. A well-known problem in probability theory, suppose each box contains one coupon, drawn independently from `math:n` equally likely types. **How many boxes would we expect to open before collecting every type of coupon?**

To solve this, lets proceed as follows.
Let `math:B` be the total number of boxes required. Working out the distribution directly feels awkward. Some boxes add a new coupon, others do not. 
Lets say we break up the collection process into stages. Let `math:b_i` be the number of additional boxes required to find a new type of coupon, after collecting `math:i-1` distinct types. We may write:
```math
B = b_1 + b_2 + ... + b_n
```
At stage `math:i`, there are `math:n-(i-1)` types of coupons we haven't collected so far. The probability that the next box gives us something new is 
```math
p_i=\frac{n-(i-1)}{n}
```

### Enter the Geometric Distribution
This is the exact waiting-time story described by a a geometric distribution!

It tells us exactly how many independent trials we should expect to perform before our first success, including the successful trial itself. Therefore for our problem we may write:

```math
\qquad \mathbb{E}[b_i]=\frac{1}{p_i}=\frac{n}{n-i+1}.
```

This is great for us, because we can use an important property of expected value: linearity of expectation.

```math
\begin{aligned}
\mathbb{E}[B]
&=\mathbb{E}[b_1+\cdots+b_n]\\
&=\mathbb{E}[b_1]+\cdots+\mathbb{E}[b_n]\\
&=\frac{n}{n}+\frac{n}{n-1}+\cdots+\frac{n}{1}\\
&=n\left(1+\frac12+\cdots+\frac1n\right)=nH_n.
\end{aligned}
```

Here `math:H_n` is the nth harmonic number: the sum of the first `math:n` reciprocals. In 2.4 we now arrive at our first result
```math
\begin{aligned}
\boxed{\mathbb{E}[B] = nH_n}
\end{aligned}
```

What is this expression actually saying? When we open our first box, we're guaranteed a new coupon. However, as our collection grows, the probability of obtaining something new gets smaller. 
When only one card remains, each box has just a `math:1/n` chance of containing it assuming independence, so that the final coupon alone takes `math:n` additional boxes on average!

This is the familiar frustration of trying to complete a master set: the closer we get, the harder it becomes to find something we don't already own.

### How much does the completion time vary?
So far we have found the expected number of boxes required, but that doesn't mean every collector will finish after opening exactly what `math:\mathbb{E}[B]` is. Some will get lucky, others might spend considerably longer trying to find their missign coupon. We need to understand the *spread* or *variance* of the distribution.

Under independent, uniform draws, the successive Geometric waiting times are independent. Therefore the variances add, and we may write:

```math
\begin{aligned}
\operatorname{Var}(B)&=\sum_{i=1}^{n}\operatorname{Var}(b_i)
\end{aligned}
```
For our Geometric distribution, each individual variance is already known:

```math
\begin{aligned}
\operatorname{Var}(b_i)&=\frac{1-p_i}{p_i^2}
\end{aligned}
```

Substituting `math:p_i=(n-i+1)/n` and reindexing with `math:k=n-i+1` we can get
```math
\begin{aligned}
\operatorname{Var}(B)&=\sum_{k=1}^{n}\frac{1-k/n}{(k/n)^2} \\
&=\sum_{k=1}^{n}\left(\frac{n^2}{k^2}-\frac{n}{k}\right) \\
&=n^2\sum_{k=1}^{n}\frac{1}{k^2}-n\sum_{k=1}^{n}\frac{1}{k} \\
&=n^2H_n^{(2)}-nH_n.
\end{aligned}
```

Here `math:H_n^{(2)}=\sum_{k=1}^{n}1/k^2` is the second-order harmonic number. This gives us the completed variance expression:

```math
\boxed{\operatorname{Var}(B)=n^2H_n^{(2)}-nH_n.}
```
We now have expressions for both the expectation and variance of the classical coupon collector problem. However, this model assumes each box contains exactly one coupon, with every coupon equally likely. 

**What happens if our box is a Pokémon booster pack, containing multiple cards with different rarities and probabilities?**

Before tackling the entire set, we can apply this classical result to a much simpler example from Pokémon's 30th Celebration: collecting all 30 Pikachu Rare cards.

```plot
intuition
Figure 1. As the collection approaches completion, the expected waiting time for the next new coupon increases.
```

## Collecting All 30 Pikachu

In Pokémon's 30th Celebration, the fifth card in every booster pack is guaranteed to contain a Pikachu Rare card. Thus, we can quite easily apply the coupon collector problem here: the booster pack is our box, and the Pikachu Rare is our coupon.

Assuming the 30 Pikachu Rare cards are equally likely, we can use our previous results to find the expected number of packs required to collect all 30:

```math
\begin{aligned}
\mathbb{E}[\mathcal P_{\mathrm{Pikachu}}]
&=30H_{30}\\
&=30\sum_{i=1}^{30}\frac{1}{i}\\
&\approx\boxed{119.85\text{ packs}}
\end{aligned}
```

Similarly, we can apply our variance expression to give us 

```math
\begin{aligned}
\operatorname{Var}(\mathcal P_{\text{Pikachu}})
&=30^2H_{30}^{(2)}-30H_{30}\\
&\approx\boxed{1331.09\text{ packs}^2}
\end{aligned}
```

The standard deviation then is
```math
\begin{aligned}
\sigma_{\mathcal P_{\text{Pikachu}}}
=\sqrt{1331.09}\
\approx\boxed{36.48\text{ packs}}
\end{aligned}
```
Our Python Monte Carlo validation step also produced a simulated mean of **118.84 packs** across 2,000 collections, which is adequately close to the analytical expectation of 119.85

**What does this mean for a collector?**

We now know the expected number of packs to collect all of the 30 Pikachu is approximately 120. However, does opening 120 packs mean a collector will complete their Pikachu set? Not necessarily!
The expectation is only an average, we can investigate this like before with the cumulative distribution function of the completion time

```math
F_{P(m)} = P(P\leq m)
```
For our 30 equally likely Pikachu cards, this can be expressed using the inclusion-exclusion principle

```math
\boxed{F_{P(m)} = \sum_{j=0}^{30}(-1)^j\binom{30}{j}(1-\frac{j}{30})^m}
```
We will explore this expression in more detail when applied to the entire master set.
Under our assumptions, opening 120 packs gives us approximately a 58.5% probability of collecting all 30 Pikachu Rares. Even though 120 packs is close to our expected completion time, there's still a substantial chance we haven't finished!
For now, this should highlight the distinction between the expected completion time and the probability of actually completing our collection after opening a given number of packs.

## Extending to the Entire Master Set

With the simpler case defined, we can move to the entire master set, excluding the three RGB Mews. We now care about all the cards inside a pack, not just its guaranteed Pikachu slot.

The collection groups and counts used in the supplied model are:

| Group | Symbol | Distinct cards |
| --- | --- | --- |
| Common | C | 68 |
| Rare | R | 18 |
| Double Rare | RR | 12 |
| Illustration Rare | IR | 18 |
| Special Illustration Rare | SIR | 10 |
| Classic Collection | CC | 30 |
| Futuristic Rare | F | 2 |
| Pikachu Rare | P | 30 |
| Foil Energy | E | 8 |
| **Model total** | | **196** |

There are six card slots, each with its own eligible rarity groups. We are not guaranteed one fixed rarity combination across every pack.

| Slot | Eligible groups | Probability |
| --- | --- | --- |
| 1-2 | Common | 100% |
| 3 | Common / IR / Classic Collection | 70.13% / 19.72% / 10.15% |
| 4 | Rare / RR / SIR / Futuristic | 73.27% / 21.02 / 4.88% / 0.83% |
| 5 | Pikachu Rare | 100% |
| 6 | Foil Energy | 100% |

For our model, I've used the following estimated rarity probabilities, from TCGplayer [2]. The exact probabilities above are those implemented in the notebook.

### Modelling assumptions

To simplify our model, I'll make a few assumptions:
1. Cards within each rarity are assumed to be equally likely. That is, if we obtain a Classic Collection card, each of the 30 possible cards has a probability of `math:\frac{1}{30}` of being selected.
2. I'll assume that each six slots in a booster pack are independent of each other, even if this may not accurately reflect how the booster packs are physically assembled at the printing factory.
3. We'll assume each booster pack is independent and identically distributed. That is, opening one pack does not affect the probability distribution of subsequent pack openings, and every pack follows the same distribution.

We will revisit the uniformity assumption later on, where we will investigate what happens when the Classic Collection cards have unequal probabilities!

## Analytical Derivation

We now turn to the master set itself. Unlike the classical coupon collector problem, where each trial gives us a *single* coupon, we're now opening booster packs containing multiple cards from different rarity distributions.

Our aim is to characterise the number of packs required to collect all 196 unique cards. After all, we are master-setters!

### The collection process

Let the collection of distinct target cards be labelled:
```math
\mathcal{C}=\{1,\ldots,196\}.
```

Let `math:\mathcal C_p` be the set of distinct target cards obtained from pack `math:p`. Our collection after opening `math:p` packs is:

```math
S_p=\bigcup_{i=1}^{p}\mathcal{C}_i,\qquad S_0=\varnothing.
```

The union makes sense here because duplicates across packs are permitted; the union removes them. A new pack may contain new cards, duplicates, or a mixture of both.

We want to determine the number of packs required to complete this master set. It makes sense for us to construct a random variable `math:\mathcal{P}`, defined as:

```math
\mathcal{P}=\min\{p\geq0:|S_p|=196\}
```

From this, it would be great if we could characterise the distribution of `math:\mathcal{P}`, as we'd then be able to find its expected value, variance, standard deviation and other statistical properties!

### From completion to missing-card events
We have now defined our random variable `math:\mathcal{P}`, describing the minimum number of packs required to complete the master set.
The easiest way to approach its distribution is through the **cumulative distribution function (CDF)**. By definition, we have:
```math
F_{\mathcal P}(p)=\Pr(\mathcal P\leq p)
```
What does this actually mean in the context of our collection? 
The event `math:\mathcal{P} \leq p` states that we have completed the master set after opening **at most `math:p` packs**. That is, we may have finished at pack `math:p`, or any earlier!

Recall that we defined the status of our master set after opening `math:p` packs is defined as

```math
S_p=\bigcup_{i=1}^{p}\mathcal{C}_i
```
An important property of this collection then is that it can only grow over time. Once we have collected a particular card, it remains in our collection! Mathematically we may write

```math
S_0\subseteq S_1 \subseteq S_2 \subseteq S_3 \cdots\subseteq S_p
\subseteq\mathcal{C}
```

Suppose then that we have completed the master set at pack 100. By definition, our collection at that point satisfies `math:S_{100} = \mathcal{C}`. But since we never remove cards from our collection, it must also follow that 

```math
S_{101} = S_{102} =\cdots\mathcal{C}
```

This gives us the equivalence 
```math
\boxed{
    \{\mathcal{P}\leq p\} = \{S_p=\mathcal{C}\}
}
```

Hence 

```math
F_{\mathcal P}(p)
=\Pr(\mathcal P\leq p)=\Pr(S_p=\mathcal C),\\
```

This formulation is incredibly useful! Rather than trying to directly determine the distribution of the first pack at which we finish, we can instead just ask:

**What is the probability that every card has appeared at least once after opening `math:p` packs?**

Before we continue, we should check that this is actually a cumulative probability. Because the number of packs is discrete, the event that we have completed our collection by pack `math:p` includes all *mutually exclusive events* that we have finished at packs `math:1,2,\ldots,p`. Thus we can write

```math
\begin{aligned}
\Pr(S_p=\mathcal C) &= \Pr(\mathcal P=1) + \Pr(\mathcal P=2) + \cdots + \Pr(\mathcal P=p)\\
&=\sum_{k=1}^{p}\Pr(\mathcal P=k)
\end{aligned}
```

This is exactly the definition of the CDF for a discrete random variable.

### What about the Probability of Finishing at Exactly Pack `math:p`?

We are also interested in the probability of completing a master set *for the first time* at pack `math:p`, rather than any point up to it. 
For this to occur, two conditions must hold simultaneously:
1. Our collection must be complete after opening pack `math:p`, so `math:S_p = \mathcal C`
2. We must not have completed our collection after pack `math:p-1`, or `math:S_{p-1}\neq\mathcal C`

These conditions can be characterised as events, which we can combine jointly. This allows us to write

```math
\Pr(\mathcal P=p)
=\Pr(S_p=\mathcal C,\ S_{p-1}\ne \mathcal C),\quad p\geq1.
```

We do not need to explicitly check each pack as if the collection was not complete at `math:S_{p-1}` it must not have been completed at all previous packs since we have shown our collection can only grow.

We can express this probability using the CDF we have defined, writing
```math
\begin{aligned}
\Pr(\mathcal P=p) &= Pr(S_p = \mathcal C) - Pr(S_{p-1} = \mathcal C)
&=\boxed{F_{\mathcal P}(p) - F_{\mathcal P}(p-1)}
\end{aligned}
```

We have now defined our probability mass function (PMF) of our completion time! 
Now, if we can characterise our CDF, we can also characterise our PMF.

*But how do we actually calculate `math:Pr(S_p = \mathcal C)`?*
* There could be any combination of cards appearing across the packs we've opened
* Many duplicates could exist along the way
Directly considering each possible completed collcetion seems rather complicated.

Instead, it may be easier to consider the card sstill missing!
This leads us towards the inclusion-exclusion principle.

### From Missing Cards to Inclusion-Exclusion

We have established that finding our CDF simplifies to calculating the probability that every card in our master set has appeared after opening `math:p` packs.

Rather than trying to account for every possible way to get that point, it is easier to consider the cards we are still missing by pack `math:p`.

For each card `math:i\in \mathcal C`, define the event
```math
M_i(p)=\{i\notin S_p\}.
```
That is, the event that card `math:i` is missing from our collection after opening `math:p` packs.
It follows that 

```math
\bigcup_{i\in \mathcal C}M_i(p)
```

represents the event that *at least one card* at pack `math:p` is missing from our master set.
Taking the complement, we can thus write:
```math
F_{\mathcal P}(p)
=1-\Pr\!\left(\bigcup_{i\in \mathcal C}M_i(p)\right).
```
How do we calculate this probability? We cannot simply add the probabilities of all the missing-card events together as they are not mutually exclusive. For example, we may still be missing both Gengar and Lugia after opening `math:p` packs. 

A useful way to deal with this overlapping is through the **inclusion-exclusion principle**. 
This will allow us to calculate the probability of a union of events by adding their individual probabilities, subtracting pairwise intersections, add triple intersections, and so on.

### A Two-Card Example

For starters, suppose we only care about finding two Classic Collection cards: Gengar and Lugia.

Let `math:G,L\in\mathcal C` represent these two cards, with `math:M_G(p)` and `math:M_L(p)` representing their respective missing-card events.

We want both cards to have appeared after opening `math:p` packs. Thus the CDF of the number of packs required to get these two cards from opening booster packs may be written as

```math
\begin{aligned}
F_{G,L}(p)
&= 1 - \Pr(M_G(p) \cup M_L(p)) \\
&= 1 - (\Pr(M_G(p)) + \Pr(M_L(p)) - \Pr(M_G(p) \cap M_L(p))\\
&= 1 - \Pr(M_G(p)) - \Pr(M_L(p)) + \Pr(M_G(p) \cap M_L(p))
\end{aligned}
```

This is our first application of the inclusion-exclusion principle! Notice we've subtracted the probability of Gengar and Lugia both remaining missing, since this possibility would otherwise have been counted twice.

The question now is how do we actually calculate these missing-card probabilities? A good place to start is just by considering only one booster pack.
What is the probability that we open a pack and *don't* receive a Gengar? What about Lugia? Or neither?
We can generalise this idea. Suppose `math:A\subseteq\mathcal C` is some collection of cards we are interested in. We can define the probability that a single booster pack avoids every card in
`math:A` as:

```math
\boxed{
    q(A)=\Pr(\mathcal C_1\cap A=\varnothing),
}
```

Recall that `math:\mathcal C_1` represents the set of distinct cards obtained from our *first* booster pack. The intersection of `math:\mathcal C_1 \cap A` represents the cards that appear in *both* our opened booster pack, and the subset we are interested in.
Therefore `math:q(A)` tells us 

**What is the probability that we open a single booster pack and receive none of the cards in `math:A`?**

For Gengar and Lugia specifically, we are interested in the subset
```math
A=\{G,L\}
```

For none of the cards in `math:A` to have appeared after `math:p` packs, every individual booster pack must have avoided `math:A`. Since we've assumed each pack is independent and identically distributed, we can multiply each of the individual avoidance probabilities `math:q(A)`

```math
\Pr(S_p\cap A=\varnothing)=q(A)^p.
```

We now can calculate the probabilities required in our inclusion-exclusion expression. Using our function `math:q(A)`, we can define the unknown probabilities in (5.16)

```math
\begin{aligned}
\Pr(M_G(p)) &= q({G})^p,\\
\Pr(M_L(p)) &= q({L})^p,\\
\Pr(M_G(p)\cap M_L(p)) &= q({G,L})^p.
\end{aligned}
```
So, all we need to do now is calculate the probability of avoiding these cards in a single booster pack.

Under our uniformity assumption, the probability of obtaining one particular Classic Collection card is

```math
\ell=\frac{0.1015}{30}.
```
That is, there are thirty Classic Collection types, and the probability of obtaining this rarity from a pack is `math:p = 0.1015`

Therefore, the probability of avoiding either Gengar or Lugia individually in a single booster pack is

```math
q({G})=q({L})=1-\ell.
```

What about avoiding both cards? Recall that a booster pack can only contain one Classic Collection card in Slot 3. Therefore, the events of drawing Gengar and drawing Lugia in a single booster pack are mutually exclusive.

This means that the probability of drawing either Gengar or Lugia is simply

```math
\Pr(\text{Gengar or Lugia})=\ell+\ell=2\ell.
```
and thus taking the complement we get
```math
q({G,L})=1-2\ell.
```

We must realise that while drawing Gengar and Lugia in a single pack is mutually exclusive, the events of both cards remaining missing after `math:p` packs are not!

We can now substitute these probabilities into our original two-card CDF:

```math
\begin{aligned}
F_{G,L}(p)
&=1-\Pr(M_G(p))-\Pr(M_L(p))\\
&\qquad+\Pr(M_G(p)\cap M_L(p))\\
&=1-q({G})^p-q({L})^p
+q({G,L})^p\\
&=\boxed{1-2(1-\ell)^p+(1-2\ell)^p}.
\end{aligned}
```

We've now characterised the cumulative distribution function of the number of packs required to collect both Gengar and Lugia!

### Generalising inclusion–exclusion

Now for the master set itself. We get to generalise what we have done to all 196 cards!

Recall that our CDF is defined in terms of the probability that none of our 196 cards remain missing after opening `math:p` packs:

```math
F_{\mathcal P}(p)
=1-\Pr\left(\bigcup_{i\in\mathcal C}M_i(p)\right).
```

We can now apply the inclusion–exclusion principle to the union of these 196 missing-card events:

```math
\begin{aligned}
F_{\mathcal P}(p)
=1-\Bigg(
&\sum_{i\in\mathcal C}\Pr(M_i(p))\\
&-\sum_{\substack{i,j\in\mathcal C\\i<j}}
\Pr(M_i(p)\cap M_j(p))\\
&+\sum_{\substack{i,j,k\in\mathcal C\\i<j<k}}
\Pr(M_i(p)\cap M_j(p)\cap M_k(p))\\
&-\cdots
\Bigg).
\end{aligned}
```
Recall that we established for any subset `math:A\subseteq\mathcal C`:

```math
\Pr\left(\bigcap_{i\in A}M_i(p)\right)=q(A)^p.
```


This allows us to substitute each intersection probability in our inclusion–exclusion expansion with the corresponding avoidance probability.

```math
\begin{aligned}
F_{\mathcal P}(p)
={}&1
-\sum_{\substack{A\subseteq\mathcal C\\|A|=1}}q(A)^p\\
&+\sum_{\substack{A\subseteq\mathcal C\\|A|=2}}q(A)^p\\
&-\sum_{\substack{A\subseteq\mathcal C\\|A|=3}}q(A)^p
+\cdots.
\end{aligned}
```

Notice that the signs alternate depending on the number of cards in the subset `math:A`. We can therefore write this more compactly as

```math
\boxed{
F_{\mathcal P}(p)
=\sum_{A\subseteq\mathcal C}(-1)^{|A|}q(A)^p.
}
```

Here, `math:|A|` denotes the number of cards in subset `math:A`. The summation includes every possible subset of our master set, including the empty subset `math:A=\varnothing`, for which `math:q(\varnothing)=1`.

**This is our generalised cumulative distribution function!**

We have now expressed the probability of completing our entire 196-card collection after `math:p` packs in terms of the single-pack avoidance probability `math:q(A)`.

### Expectation and variance from the CDF

We can now express the expected number of packs required and its variance of the completion time.
For a non-negative, integer-valued random variable, we can use the **tail-sum identity**. Since `math:1 - F_{\mathcal P(p)}` represents the probability that our collection remains incomplete after opening `math:p` packs, we can obtain

```math
\mathbb E[\mathcal P]
=\sum_{p=0}^{\infty}(1-F_{\mathcal P}(p)).
```

Similarly, the second moment can be expressed using LOTUS
```math
\mathbb E[\mathcal P^2]
=\sum_{p=0}^{\infty}(2p+1)(1-F_{\mathcal P}(p)).
```

We can then calculate the variance using

```math
\operatorname{Var}(\mathcal P)
=\mathbb E[\mathcal P^2]-\mathbb E[\mathcal P]^2.
```
We now have expressions for the expectation and variance, but we still need to determine `math:q(A)` to evaluate our CDF. This requires us to model the booster pack specifically.

### Deriving the six-slot avoidance probability

We have our expressed our CDF in terms of the single-pack avoidance probability `math:q(A)`. The final step is to calculate the probability using our six-slot booster pack model!

Recall that each slot has its own rarity distribution. For some subset `math:A\subseteq\mathcal C`, we need to determine the probability that none of the six slots contains a card in `math:A`.

Let's start by considering a particular rarity group `math:r`. Define
```math
a_r=|A\cap C_r|,\qquad n_r=|C_r|.
```
`math:a_r` represents the number of cards in our subset `math:A` belonging to rarity `math:r`. `math:n_r` is the total number of cards in that rarity.

Under our uniform assumption, the probability of avoiding `math:A` conditional on drawing rarity `math:r` is:

```math
\Pr(\text{avoid }A\mid r)=1-\frac{a_r}{n_r}.
```

An example to think about: if `math:A` contains 5 of 30 classic collection cards, and we draw that rarity, the probability that it is not one of those five is simply `math:25/30`.

We can now apply this to our booster slots.

**Slots 1 and 2: common cards.**
Both slots are guaranteed to contain common cards. Using assumed independence between slots, their combined avoided probability is simply the product 

```math
q_{1,2}(A)=\left(1-\frac{a_c}{68}\right)^2.
```

**Slot 3: common, IR, or Classic Collection.** This slot can contain multiple rarities. We can apply the law of total probability to find:

```math
\begin{aligned}
q_3(A)={}&0.7013\left(1-\frac{a_c}{68}\right)\\
&+0.1972\left(1-\frac{a_{IR}}{18}\right)\\
&+0.1015\left(1-\frac{a_{cc}}{30}\right).
\end{aligned}
```

Each term represents the probability of obtaining a particular rarity multiplied by the probability that the card avoids `math:A`.

**Slot 4: Rare, RR, SIR, or Futuristic.** Again using total probability:

```math
\begin{aligned}
q_4(A)={}&0.7327\left(1-\frac{a_R}{18}\right)\\
&+0.2102\left(1-\frac{a_{RR}}{12}\right)\\
&+0.0488\left(1-\frac{a_{SIR}}{10}\right)\\
&+0.0083\left(1-\frac{a_F}{2}\right).
\end{aligned}
```

**Slots 5 and 6: Pikachu Rare and Foil Energy.** These slots have fixed rarities, so their avoidance probabilities are:

```math
q_5(A)=1-\frac{a_P}{30},\qquad q_6(A)=1-\frac{a_E}{8}.
```

We now have the avoidance probabilities for all six slots!

To combine these, let `math:E_j(A)` be the event that slot `math:j` contains none of the cards in our subset `math:A`

For an entire booster pack to avoid `math:A`, each individual slot must avoid that subset. This is therefore the intersection of our six events:

```math
q(A)=\Pr\!\left(\bigcap_{j=1}^{6}E_j\right)
```

Since we've assumed independence betwene slots, we can apply the multiplication rule:
```math
q(A)=\prod_{j=1}^{6}\Pr(E_j(A)).
```
Substituting our individual slot probabilities found above, we obtain

```math
\boxed{
\begin{aligned}
q(A)={}&\left(1-\frac{a_C}{68}\right)^2
q_3(A)q_4(A)\\
&\times\left(1-\frac{a_P}{30}\right)
\left(1-\frac{a_E}{8}\right).
\end{aligned}
}
```
`math:q(A)` has now been characterised for an arbitrary subset of our 196-card master set.

Recall our generalised CDF:

```math
F_{\mathcal P}(p)
=\sum_{A\subseteq\mathcal C}(-1)^{|A|}q(A)^p.
```

Substituting our six-slot avoidance probability, we finally obtain

```math
\boxed{
\begin{aligned}
F_{\mathcal P}(p)
=\sum_{A\subseteq\mathcal C}
(-1)^{|A|}
\Bigg[
&\left(1-\frac{a_C}{68}\right)^2
q_3(A)q_4(A)\\
&\times\left(1-\frac{a_P}{30}\right)
\left(1-\frac{a_E}{8}\right)
\Bigg]^p.
\end{aligned}
}
```
This gives us an analytical expression for the probability of completing our master set after opening `math:p` packs, under our modelling assumptions!

Although the distribution and its moments have exact analytical expressions, direct evaluation is computationally expensive. With 196 distinct cards, there are `math:2^{196}` possible subsets appearing in the inclusion-exclusion summation. 

As a result, we'll use **Monte Carlo simulation** to estimate the completion-time distribution and its statistical properties, as well as investigate what happens when we relax our uniformity assumption.


## Monte Carlo Simulation

We spent a lot of time developing an analytical expression for the number of packs required to complete our master set. Unfortunately evaluating it directly would be computationally demanding!

Instead, we can use **Monte Carlo simulation** to estimate the distribution by repeatedly simulating the collection process!

### Simulating our Master Set

The idea is relatively simple. We simulation repeatedly opening booster packs according to the six-slot model, keeping track of each unique card we obtain.

Once all 196 cards have been collected, we record how many packs were required to get to this point. We repeat the simulation thousands of times to investigate how the completion time varies!

For `math:M` independent simulations, let 

```math
\mathcal P_1,\mathcal P_2,\ldots,\mathcal P_M.
```

represent the number of packs required in each trial.

The estimated expectation and sample variance then are:

```math
\begin{aligned}
\overline{\mathcal P}
&=\frac1M\sum_{j=1}^{M}\mathcal P_j,\\
s_{\mathcal P}^2
&=\frac{1}{M-1}\sum_{j=1}^{M}(\mathcal P_j-\overline{\mathcal P})^2.
\end{aligned}
```

### Python implementation

I've implemented this simulation in Python using our rarity probabilities to randomly generate each of the six booster slots.

Each card is identified by its rarity and an index slot within that rarity: `(rarity, index)`. The `open_pack` function generates a booster pack, while a Python `set` keeps track of unique cards obtaining, automatically ignoring duplicates. 

The collection loop is quite straightforward:

```python
def simulate_one_collection(rng):
    """
        Simulates opening packs until a full collection is obtained.
    """

    collection = set()
    packs_opened = 0

    while len(collection) < 196: # Total number of unique cards
        pack = open_pack(rng)
        collection.update(pack)
        packs_opened += 1
    return packs_opened
```

I ran **2,000 independent simulations** under our baseline model where we assume uniform card probabilities within each rarity type.

The results were
- **Mean:** 1,194.72 packs
- **Standard Deviation:** 359.19 packs
- **Sample variance:**  129,016.8 packs`math:^2`

```plot
baseline
Figure 3. Distribution of completion times across 2,000 simulated master sets. The dashed line represents the sample mean.
```

Notice the substantial spread in the number of packs required. Although the average is approximately 1,195, some finish considerably earlier at 500 packs, whilst others require 3000!

### Validation and convergence

Before relying on our simulation, we should check whether it reproduces results that we already know analytically.

Recall that we can calculate the expected completion time for the Pikachu Rare collection using the classical coupon collector problem. Similarly, we can calculate the expected number of packs required to collect all 30 Classic Collection cards, accounting for their 10.15% chance of appearing in any given pack.

I simulated two simpler problems separately, and compared their results with our analytical expectations:

| Validation case | Analytical expectation | Simulated mean | Simulations |
| --- | --- | --- | --- |
| Pikachu Rare Collection | 119.85 packs | 118.84 packs | 2,000 |
| Classic Collection | 1,180.78 packs | 1,170.42 packs | 5,000 |

Both simulated means are reasonably close to their analytical expectations, providing a useful check of our implementation. The remaining differences are consistent with the sampling variation we expect from a finite number of simulations, although these comparisons alone do not establish that the implementation is error-free.

We can also investigate how our estimated mean changes as we increase the number of simulations. For `math:n` completed simulations, an approximate 95% confidence interval for our estimated mean is

```math
\overline{\mathcal P}_n\ \pm\ 1.96\,\frac{s_n}{\sqrt n},\qquad n\geq2.
```

Here, `math:s_n/\sqrt n` is the estimated standard error of our sample mean. As we increase the number of simulations, this uncertainty should generally decrease.

```plot
convergence
Figure 4. Running mean and approximate 95% confidence intervals across 2,000 simulated collections.
```
After 2,000 simulations, our estimated 95% confidence interval for the mean was 1,178.98–1,210.46 packs. We now have a baseline estimate for the number of packs required to complete our master set. But what happens if cards within the same rarity aren't equally likely? This brings us to our sensitivity analysis.

## Sensitivity Analysis

So far, our model has assumed that every card within a particular rarity is equally likely to be drawn.  But what if this assumption isn't correct?

Recall that in the introduction, we discussed the possibility that certain Classic Collection cards are more difficult to obtain than others. A community analysis of 20,000 recorded pack openings [5] suggested that the probabilities may not be uniform.

I thought it would be interesting to investigate how much this could affect the number of packs required to complete our master set.

### Modelling Unequal Probabilities

For this experiment, I've used the the Classic Collection data from the Reddit analysis [5], which records **1,705 Classic Collection pulls across 16,760 booster packs**

The recorded counts for all 30 Classic Collection cards are shown below:

```classic-counts
observed
```

Using these counts, we can estimate the probability of obtaining each individual card, conditional on having pulled a Classic Collection card!

For example, Gengar was pulled 44 times and Lugia 48 times. Their respective probabilities may be eastimated as

```math
\Pr(G\mid CC) = \frac{44}{1705},
\qquad
\Pr(L\mid CC) = \frac{48}{1705}
```

These probabilities are different from our original assumption where each Classic Collection card uniformly had a probability of `math:1/30`. I've kept the overall probability of pulling a Classic Collection card at 10.15%, all other rarity probabilities and modelling assumptions remain unchanged.

### Comparing the Results
I ran another 2,000 simulated collections using these new probabilities and compared the results with our original uniform model.

| Statistic | Uniform | Nonuniform |
| --- | --- | --- |
| Mean packs | 1,194.72 | 1,300.63 | 
| Standard Deviation | 359.19 | 439.83 |
| Median | 1,137.5 | 1,220.5 | 
| 90th Percentile | 1,673 | 1,863 | 

```plot
comparison
Figure 5. Comparison of completion times across 2,000 simulated collections under uniform and nonuniform Classic Collection probabilities.
```

Interestingly, the average number of packs required increased from approx. 1,195 to 1,301 packs!
Thats an increase of **106 packs, or 8.86%** simply from changing the probabilities within one rarity group.

We can also see that the standard deviation and 90th percentile have increased, and is further illustrated in Figure 5. This suggests that the alternative model indicates longer average completion time and greater variation between collections.

However, we should remember that these probabilities are estimated from recorded pack openings. They may not represent the exact probabilities used by the manufacturer.

Nevertheless, this experiment demonstrates how sensitive the coupon collector problem can be to unequal probabilities, particularly when some cards become more difficult to obtain than others.

## Discussion and Limitations

Our simulations suggest that completing the 195-card master set required approximately **1,195 packs** under uniform assumptions, and extending to **1,301** packs when we use the observed Classic Collection frequencies.

However, it is important to note that these are averages. As we saw in the Monte Carlo simulation, there can be substantial variation in the number of packs required to complete the set.

### Why is the Classic Collection so important?
An interesting observation to note is just how much the Classic Collection contributes to the overall completion time.

Under our uniform assumption we calculated the expected number of packs to complete the Classic Collection:

```math
\mathbb E[\mathcal P_{CC}] 
= \frac{30H_{30}}{0.1015}
\approx 1180.78\text{ packs}
```

Compare this with our simulated mean of `math:1,1974.72` packs to complete the entire 196-card collection! The expected completion times are remarkably similar.

Since we cannot complete our master set without collecting all 30 Classic Collection cards, we know that
```math
\mathcal P\geq\mathcal P_{CC}
```
This helps explain why the Classic Collection is such an important constraint on our collection process.

It also gives us some intuition for our sensitivity analysis. When certain Classic Collection cards become less likely to appear, the waiting time for those final missing cards can increase considerably, even if the overall rarity pull rate remains unchanged.

### Limitations of Our Model
Of course, our analysis has relied on several assumptions.

We assumed each booster pack and its individual slots are independent, and that the rarity probabilities source accurately reflect the population statistics. Actual booster pack manufacturing may not follows these assumptions exactly.

Furthermore, while our nonuniform assumption uses recorded frequencies for the 30 Classic Collection cards, these are still estimates over a finite sample and do not necessarily represent the population.

Increasing the number of simulations would help reduce uncertainty in our estimated averages, but would not eliminate uncertainty in the underlying pull rates.

Finally, we've excluded the three RGB Mews due to insufficient pull-rate information. Including these particularly rare cards could substantially change our results.

## Conclusion

The classical coupon collector problem gives us a starting point for a guaranteed single-card slot. The full collection generalises that problem to multiple cards per pack, rarity mixtures, and potentially nonuniform card probabilities. Inclusion–exclusion specifies the distribution under the model; Monte Carlo simulation makes its behaviour practical to investigate.

Under the assumptions used here, the uniform model estimates approximately **1,195 packs** to complete the collection. Using the observed frequencies for all 30 Classic Collection cards raises that estimate to approximately **1,301 packs**, an increase of **8.86%**. For a master-set collector, the main lesson is that probabilities within a rarity group can matter as well as the rarity's overall pull rate.

These results concern the 196-card collection without the RGB Mews. Incorporating those cards, pack costs, or the choice between opening packs and buying singles would require further modelling.

## References and Code

1. [PriceCharting: Pokémon 30th Celebration Booster Pack](https://www.pricecharting.com/game/pokemon-30th-celebration/booster-pack). Price-context reference supplied in the draft; not a source for model pull rates.

2. [TCGplayer: Pokémon TCG—30th Celebration Pull Rates](https://www.tcgplayer.com/content/article/Pok%C3%A9mon-TCG-30th-Celebration-Pull-Rates/587b3657-481a-4ab8-827c-68cd3ab585b0/). Rarity-rate source attributed in the supplied experiment script; exact decimals remain subject to source review.

3. [Keywire: 30th Celebration by the Numbers](https://keywire.io/signals/30th-celebration-by-the-numbers-20-000-packs-of-pull-rates-and-why-sealed-is-tra). Secondary coverage of community pull-rate analysis. The complete card-level inputs used here are taken directly from the Reddit appendix [5], rather than this summary.

4. Author’s simulation materials: `simulation.ipynb`, `pokemon_nonuniform_experiment.py`, and `generate_completion_cdf.py`. The comparison reuses the notebook's pack-generation method with the complete observed-frequency vector, saving 2,000 individual completion times per model. The CDF and comparison histograms are regenerated from those samples; the baseline histogram and convergence figure retain the unchanged baseline results.

5. u/Alive_Possible_1333, [“I recorded 30th pull rates on 20,000 pack openings.”](https://www.reddit.com/r/PokemonTCG/comments/1x4jr24/i_recorded_30th_pull_rates_on_20000_pack_openings/), r/PokemonTCG. The “Bonus appendix · Classic Collection”, page 3 of 4, supplies all 30 individual counts: 1,705 hits across 16,760 card-level-tracked packs. This is distinct from the post's overall 20,000-pack tally. The community analysis was compiled from recorded livestream openings; the author notes overlap with previously published opening datasets, including TCGplayer, so these sources should not be pooled as independent samples.

6. Joseph K. Blitzstein and Jessica Hwang (2019), [*Introduction to Probability*, second edition](https://www.routledge.com/Introduction-to-Probability--Second-Edition/Blitzstein-Hwang/p/book/9781138369917). Chapman & Hall/CRC.

The notebook, complete count table, seeds, individual completion times, and figure-generation code are retained locally with the research materials. A public repository or notebook-download link has not been supplied.
