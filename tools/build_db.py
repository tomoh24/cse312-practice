"""Builds data/problems.json for the CSE 312 practice app.
All problems are original. Numeric answers were checked in Python before being written here."""
import json, os

TOPICS = [
    ("counting", "Counting", "C"),
    ("probability", "Probability & Bayes", "P"),
    ("expectation", "Expectation & variance", "E"),
    ("discrete", "Discrete distributions", "D"),
    ("continuous", "Continuous RVs", "R"),
    ("clt", "Central limit theorem", "L"),
    ("joint", "Joint & conditional", "J"),
    ("bounds", "Tail bounds", "T"),
    ("mle", "Maximum likelihood", "M"),
    ("markov", "Markov chains", "K"),
]

P = []
def add(topic, diff, title, statement, hints, steps, answer, tool, mins):
    P.append(dict(id=f"{topic[:3]}-{sum(1 for p in P if p['topic']==topic)+1}", topic=topic, difficulty=diff,
                  title=title, statement=statement, hints=hints, steps=steps, answer=answer, tool=tool, minutes=mins))

# ── Counting ────────────────────────────────────────────────
add("counting","easy","Passwords with no repeats",
 r"A password is 6 lowercase letters (26 choices each) with no letter used twice. How many passwords are possible?",
 [r"Does order matter? Can letters repeat?",r"Fill the 6 positions one at a time."],
 [r"Order matters and nothing repeats, so this is a 6-permutation of 26.",
  r"\(26\cdot25\cdot24\cdot23\cdot22\cdot21 = \dfrac{26!}{20!}\)."],
 r"\(\dfrac{26!}{20!} = 165{,}765{,}600\)","k-permutation",3)
add("counting","easy","A committee with a feud",
 r"Choose a 4-person committee from 10 people. Two of them, Ana and Ben, refuse to serve together. How many committees are allowed?",
 [r"Count all committees, then remove the bad ones.",r"A bad committee contains both Ana and Ben. How many ways to fill the other two seats?"],
 [r"All committees: \(\binom{10}{4} = 210\).",
  r"Bad committees contain both Ana and Ben; choose the other 2 from the remaining 8: \(\binom{8}{2} = 28\).",
  r"Complement: \(210 - 28\)."],
 r"\(182\)","complement",4)
add("counting","medium","Integer solutions with a floor",
 r"How many integer solutions does \(x_1+x_2+x_3+x_4 = 12\) have with all \(x_i \ge 0\) and \(x_1 \ge 2\)?",
 [r"Stars and bars counts nonnegative solutions.",r"Handle \(x_1\ge2\) by giving \(x_1\) two stars up front."],
 [r"Substitute \(y_1 = x_1 - 2 \ge 0\): now \(y_1+x_2+x_3+x_4 = 10\).",
  r"Stars and bars with \(n=10\) stars and \(k=4\) bins: \(\binom{10+4-1}{4-1} = \binom{13}{3}\)."],
 r"\(\binom{13}{3} = 286\)","stars and bars",5)
add("counting","easy","Rearranging PEPPER",
 r"How many distinct arrangements of the letters in PEPPER are there?",
 [r"Count letters of each type.",r"Divide out swaps of identical letters."],
 [r"6 letters: P×3, E×2, R×1.",
  r"Multinomial: \(\dfrac{6!}{3!\,2!\,1!} = \dfrac{720}{12}\)."],
 r"\(60\)","multinomial",3)
add("counting","medium","Divisible by 3, 5 or 7",
 r"How many integers from 1 to 1000 are divisible by 3, 5, or 7?",
 [r"“Or” over overlapping sets: inclusion-exclusion.",r"A number divisible by 3 and 5 is divisible by 15."],
 [r"Singles: \(\lfloor 1000/3\rfloor + \lfloor1000/5\rfloor + \lfloor1000/7\rfloor = 333+200+142 = 675\).",
  r"Pairs: \(\lfloor1000/15\rfloor + \lfloor1000/21\rfloor + \lfloor1000/35\rfloor = 66+47+28 = 141\).",
  r"Triple: \(\lfloor1000/105\rfloor = 9\).",
  r"Total: \(675 - 141 + 9\)."],
 r"\(543\)","inclusion-exclusion",6)
add("counting","hard","Two pair in poker",
 r"How many 5-card hands from a standard 52-card deck are “two pair” (two cards of one rank, two of another rank, and a fifth card of a third rank)?",
 [r"Choose the two pair ranks together, as a set, so you don’t count the pairs in both orders.",r"Then pick suits for each pair, then the fifth card."],
 [r"Ranks for the pairs: \(\binom{13}{2} = 78\) (unordered: which pair is “first” doesn’t matter).",
  r"Suits for each pair: \(\binom42^2 = 36\).",
  r"Fifth card: one of the other 11 ranks, any of 4 suits: \(11\cdot4 = 44\).",
  r"Product: \(78\cdot36\cdot44\)."],
 r"\(123{,}552\)","product rule (avoid overcounting)",8)
add("counting","medium","Pigeonhole on last digits",
 r"Show that among any 11 integers, two of them have a difference divisible by 10.",
 [r"What are the pigeons, and what are the holes?",r"Two numbers with the same last digit differ by a multiple of 10."],
 [r"Pigeons: the 11 integers. Holes: last digits \(0,1,\dots,9\) (10 holes).",
  r"11 pigeons in 10 holes ⇒ two integers \(a,b\) share a last digit.",
  r"Then \(a \equiv b \pmod{10}\), so \(10 \mid a-b\). ∎"],
 r"Proof (pigeonhole)","pigeonhole",4)
add("counting","medium","Seating with a pair together",
 r"8 people sit in a row. Two friends insist on sitting next to each other. How many seatings are possible?",
 [r"Glue the two friends into one block.",r"Don’t forget the block can be in either internal order."],
 [r"Treat the pair as one block: 7 units to arrange, \(7!\) ways.",
  r"The pair can sit in 2 internal orders.",
  r"\(2\cdot7! = 10{,}080\)."],
 r"\(10{,}080\)","block trick",4)

# ── Probability ─────────────────────────────────────────────
add("probability","easy","Dice summing to 8",
 r"Roll two fair six-sided dice. What is the probability the sum is 8?",
 [r"Use ordered pairs so outcomes are equally likely."],
 [r"36 equally likely ordered pairs.",
  r"Sum 8: (2,6),(3,5),(4,4),(5,3),(6,2) — 5 outcomes."],
 r"\(\tfrac{5}{36}\)","equally likely",2)
add("probability","easy","Two hearts in a row",
 r"Draw 2 cards without replacement from a standard deck. What is the probability both are hearts?",
 [r"Chain rule: first card, then second given the first."],
 [r"\(P = \tfrac{13}{52}\cdot\tfrac{12}{51}\)."],
 r"\(\tfrac{1}{17} \approx 0.0588\)","chain rule",2)
add("probability","medium","Which machine made it?",
 r"Machine A makes 60% of a factory’s parts with a 2% defect rate; machine B makes the other 40% with a 5% defect rate. A part is defective. What’s the probability it came from B?",
 [r"You know P(defective | machine). You want P(machine | defective).",r"Denominator: law of total probability."],
 [r"LTP: \(P(D) = 0.6(0.02) + 0.4(0.05) = 0.012 + 0.020 = 0.032\).",
  r"Bayes: \(P(B\mid D) = \dfrac{0.4(0.05)}{0.032} = \dfrac{0.020}{0.032}\)."],
 r"\(\tfrac58 = 0.625\)","Bayes + LTP",5)
add("probability","medium","At least one six",
 r"Roll two fair dice. Given that at least one die shows a 6, what is the probability both do?",
 [r"Restrict the sample space to outcomes with at least one 6.",r"How many ordered pairs have at least one 6?"],
 [r"At least one 6: \(36 - 25 = 11\) outcomes.",
  r"Both 6: just (6,6).",
  r"\(P = 1/11\)."],
 r"\(\tfrac{1}{11}\)","conditional probability",3)
add("probability","medium","Independent or not?",
 r"Roll one fair die. Let \(A\) = “even” and \(B\) = “at most 4.” Are \(A\) and \(B\) independent?",
 [r"Check the product rule exactly."],
 [r"\(P(A) = \tfrac12\), \(P(B) = \tfrac46 = \tfrac23\).",
  r"\(A\cap B = \{2,4\}\), so \(P(A\cap B) = \tfrac13\).",
  r"\(P(A)P(B) = \tfrac12\cdot\tfrac23 = \tfrac13\). Equal ⇒ independent."],
 r"Yes, independent","independence check",3)
add("probability","medium","Exactly two red",
 r"An urn has 4 red and 6 blue balls. Draw 3 without replacement. What is the probability exactly 2 are red?",
 [r"Count unordered sets of 3."],
 [r"Total: \(\binom{10}{3} = 120\).",
  r"Favorable: \(\binom42\binom61 = 6\cdot6 = 36\).",
  r"\(36/120\)."],
 r"\(\tfrac{3}{10}\)","counting / hypergeometric",4)
add("probability","hard","The two-headed coin",
 r"A drawer has one fair coin and one two-headed coin. You pick one at random and flip it twice: heads both times. What is the probability you picked the two-headed coin?",
 [r"Prior is 1/2 for each coin.",r"P(HH | fair) = 1/4, P(HH | two-headed) = 1."],
 [r"LTP: \(P(HH) = \tfrac12\cdot\tfrac14 + \tfrac12\cdot1 = \tfrac58\).",
  r"Bayes: \(P(\text{2H}\mid HH) = \dfrac{1/2}{5/8}\)."],
 r"\(\tfrac45\)","Bayes",5)
add("probability","medium","Parallel then series",
 r"Three components work independently with probability 0.9 each and are wired in parallel. That block is in series with a fourth component that works with probability 0.95. What is the probability the system works?",
 [r"Parallel works unless all fail.",r"Series needs both parts to work."],
 [r"Parallel block: \(1 - 0.1^3 = 0.999\).",
  r"Series with the fourth: \(0.999 \times 0.95\)."],
 r"\(0.94905\)","independence: series/parallel",4)

# ── Expectation & variance ─────────────────────────────────
add("expectation","easy","Variance of a 4-sided die",
 r"\(X\) is uniform on \(\{1,2,3,4\}\). Find \(E[X]\), \(E[X^2]\) and \(\mathrm{Var}(X)\).",
 [r"LOTUS for \(E[X^2]\).",r"\(\mathrm{Var} = E[X^2]-E[X]^2\)."],
 [r"\(E[X] = (1+2+3+4)/4 = 2.5\).",
  r"\(E[X^2] = (1+4+9+16)/4 = 7.5\).",
  r"\(\mathrm{Var}(X) = 7.5 - 6.25\)."],
 r"\(2.5,\ 7.5,\ 1.25\)","LOTUS",3)
add("expectation","easy","Linear transformations",
 r"\(E[X] = 4\) and \(\mathrm{Var}(X) = 2\). Find \(E[3X-2]\) and \(\mathrm{Var}(3X-2)\).",
 [r"Shifts don’t change variance; scaling squares."],
 [r"\(E[3X-2] = 3\cdot4 - 2 = 10\).",
  r"\(\mathrm{Var}(3X-2) = 3^2\cdot2 = 18\)."],
 r"\(10\) and \(18\)","linearity",2)
add("expectation","medium","Distinct faces in 10 rolls",
 r"Roll a fair die 10 times. What is the expected number of distinct faces that appear?",
 [r"One indicator per face.",r"P(face \(j\) appears) = 1 − P(it never appears)."],
 [r"Let \(X_j = 1\) if face \(j\) appears at least once; \(X = \sum_{j=1}^6 X_j\).",
  r"\(P(X_j = 1) = 1 - (5/6)^{10}\).",
  r"Linearity: \(E[X] = 6\left(1-(5/6)^{10}\right)\)."],
 r"\(6\left(1-(5/6)^{10}\right) \approx 5.03\)","indicators + linearity",5)
add("expectation","medium","Bins with exactly one ball",
 r"Throw 20 balls independently and uniformly into 10 bins. What is the expected number of bins with exactly one ball?",
 [r"Indicator per bin.",r"Exactly one ball in bin \(i\) is a binomial probability."],
 [r"Balls in bin \(i\) ~ Bin(20, 1/10).",
  r"\(P(\text{exactly } 1) = 20\cdot\tfrac1{10}\cdot(0.9)^{19}\).",
  r"Times 10 bins: \(20\cdot0.9^{19}\)."],
 r"\(20(0.9)^{19} \approx 2.70\)","indicators + binomial",6)
add("expectation","medium","Descents in a permutation",
 r"Shuffle the numbers \(1,\dots,n\) uniformly. A descent is a position \(i\) (\(1\le i<n\)) where the number in spot \(i\) is bigger than the one in spot \(i+1\). Expected number of descents?",
 [r"Indicator for each adjacent pair of positions.",r"By symmetry, which of two adjacent numbers is bigger?"],
 [r"\(X_i = 1\) if spot \(i\) holds a bigger number than spot \(i+1\).",
  r"By symmetry \(P(X_i = 1) = \tfrac12\).",
  r"\(E[X] = (n-1)\cdot\tfrac12\)."],
 r"\(\dfrac{n-1}{2}\)","indicators + symmetry",4)
add("expectation","hard","Uncorrelated but dependent",
 r"\(X\) is uniform on \(\{-1,0,1\}\) and \(Y = X^2\). Show \(\mathrm{Cov}(X,Y) = 0\) but \(X\) and \(Y\) are not independent.",
 [r"Compute \(E[XY] = E[X^3]\).",r"For dependence, find one pair of values where the joint probability isn’t the product."],
 [r"\(E[X] = 0\), \(E[XY] = E[X^3] = 0\), so \(\mathrm{Cov} = 0 - 0\cdot E[Y] = 0\).",
  r"\(P(X=0, Y=1) = 0\), but \(P(X=0)P(Y=1) = \tfrac13\cdot\tfrac23 \ne 0\). Dependent."],
 r"Cov = 0, yet dependent","covariance vs independence",5)

# ── Discrete distributions ─────────────────────────────────
add("discrete","easy","Spam in a batch",
 r"15% of emails are spam, independently. In a batch of 20 emails, what is the probability exactly 3 are spam?",
 [r"Fixed number of independent trials, same p."],
 [r"\(X \sim \text{Bin}(20, 0.15)\).",
  r"\(P(X=3) = \binom{20}{3}(0.15)^3(0.85)^{17}\)."],
 r"\(\binom{20}{3}(0.15)^3(0.85)^{17} \approx 0.243\)","binomial",3)
add("discrete","easy","First six on the fourth roll",
 r"Roll a fair die until the first 6. What is the probability that takes exactly 4 rolls? What is the expected number of rolls?",
 [r"Waiting for one success: geometric."],
 [r"\(X\sim\text{Geo}(1/6)\): \(P(X=4) = (5/6)^3(1/6) = 125/1296\).",
  r"\(E[X] = 1/p = 6\)."],
 r"\(\tfrac{125}{1296}\approx0.0965\); \(E=6\)","geometric",3)
add("discrete","medium","Calls in half an hour",
 r"Calls arrive at a help desk at 4 per hour on average, as a Poisson process. What is the probability of at least 2 calls in the next 30 minutes?",
 [r"Scale the rate to the window: λ for 30 minutes.",r"At least 2 = 1 − P(0) − P(1)."],
 [r"Window is half an hour, so \(\lambda = 4\cdot\tfrac12 = 2\).",
  r"\(P(X\ge2) = 1 - e^{-2} - 2e^{-2} = 1-3e^{-2}\)."],
 r"\(1-3e^{-2}\approx0.594\)","Poisson",4)
add("discrete","medium","Waiting for three sixes",
 r"Roll a fair die until you have seen three 6s. Find the expected number of rolls and the variance.",
 [r"Waiting for the r-th success.",r"NegBin is a sum of r independent geometrics."],
 [r"\(X\sim\text{NegBin}(3, 1/6)\).",
  r"\(E[X] = r/p = 18\).",
  r"\(\mathrm{Var}(X) = r(1-p)/p^2 = 3\cdot\tfrac56\cdot36 = 90\)."],
 r"\(E=18,\ \mathrm{Var}=90\)","negative binomial",4)
add("discrete","medium","Quality control",
 r"A lot of 50 chips contains 5 defective ones. An inspector samples 4 chips without replacement. What is the probability none are defective?",
 [r"Without replacement: hypergeometric."],
 [r"\(P = \dfrac{\binom{5}{0}\binom{45}{4}}{\binom{50}{4}}\)."],
 r"\(\binom{45}{4}/\binom{50}{4} \approx 0.647\)","hypergeometric",4)
add("discrete","hard","Shared birthday today",
 r"500 people are at a stadium. Each has birthday today with probability 1/365, independently. Approximate the probability at least 2 of them have a birthday today.",
 [r"Large n, small p: Poisson approximation with λ = np.",r"At least 2 = 1 − P(0) − P(1)."],
 [r"\(X\sim\text{Bin}(500, 1/365) \approx \text{Poi}(\lambda)\), \(\lambda = 500/365 \approx 1.370\).",
  r"\(P(X\ge2) \approx 1 - e^{-\lambda}(1+\lambda)\)."],
 r"\(\approx 0.398\)","Poisson approximation",5)
add("discrete","easy","Memoryless retries",
 r"Each login attempt succeeds with probability 0.2, independently. You have already failed 5 times. What is the probability you need more than 3 additional attempts?",
 [r"The geometric is memoryless.",r"\(P(X > k) = (1-p)^k\)."],
 [r"Memorylessness: past failures don’t matter.",
  r"\(P(\text{more than 3 more}) = 0.8^3\)."],
 r"\(0.512\)","memorylessness",2)

# ── Continuous ─────────────────────────────────────────────
add("continuous","easy","Normalize a density",
 r"\(X\) has density \(f(x) = cx^2\) on \([0,2]\) and 0 elsewhere. Find \(c\) and \(P(X>1)\).",
 [r"Total area is 1."],
 [r"\(\int_0^2 cx^2\,dx = \tfrac{8c}{3} = 1 \Rightarrow c = \tfrac38\).",
  r"\(P(X>1) = \int_1^2 \tfrac38x^2\,dx = \tfrac18(8-1) = \tfrac78\)."],
 r"\(c=\tfrac38,\ P(X>1)=\tfrac78\)","density basics",4)
add("continuous","medium","Mean and variance from a density",
 r"For the density \(f(x) = \tfrac38x^2\) on \([0,2]\), find \(E[X]\) and \(\mathrm{Var}(X)\).",
 [r"\(E[X^k] = \int x^k f(x)\,dx\)."],
 [r"\(E[X] = \tfrac38\int_0^2 x^3dx = \tfrac38\cdot4 = 1.5\).",
  r"\(E[X^2] = \tfrac38\int_0^2x^4dx = \tfrac38\cdot\tfrac{32}{5} = 2.4\).",
  r"\(\mathrm{Var} = 2.4 - 2.25 = 0.15\)."],
 r"\(1.5\) and \(0.15\)","continuous expectation",5)
add("continuous","easy","Waiting for the bus",
 r"Your wait for a bus is uniform on \([0, 20]\) minutes. What is the probability you wait between 5 and 12 minutes? What is the expected wait?",
 [r"Uniform: probability = length fraction."],
 [r"\(P = (12-5)/20 = 7/20\).",
  r"\(E = (0+20)/2 = 10\)."],
 r"\(0.35\); \(10\) minutes","uniform",2)
add("continuous","medium","Lightbulb lifetime",
 r"A bulb’s life is exponential with mean 800 hours. (a) P(lasts more than 1000 hours)? (b) It has already lasted 600 hours. P(it lasts at least 400 more)?",
 [r"Mean 800 ⇒ λ = 1/800.",r"(b) is memorylessness."],
 [r"(a) \(P(X>1000) = e^{-1000/800} = e^{-1.25}\).",
  r"(b) Memoryless: \(P(X>1000\mid X>600) = P(X>400) = e^{-0.5}\)."],
 r"(a) \(\approx0.287\) (b) \(\approx0.607\)","exponential",4)
add("continuous","medium","Three servers race",
 r"Three independent servers finish in Exp(1), Exp(2), Exp(3) time. What is the probability server 1 finishes first? What is the expected time until the first finish?",
 [r"The min of independent exponentials is exponential with the summed rate.",r"The winner is chosen in proportion to its rate."],
 [r"First finish \(\sim\text{Exp}(1+2+3) = \text{Exp}(6)\), so expected time \(1/6\).",
  r"\(P(\text{server 1 first}) = \tfrac{1}{1+2+3} = \tfrac16\)."],
 r"\(\tfrac16\) and \(\tfrac16\)","racing exponentials",4)
add("continuous","easy","Tall enough",
 r"Heights are \(N(170, 49)\) cm. What fraction of people are taller than 180 cm?",
 [r"σ = 7, not 49."],
 [r"\(z = (180-170)/7 \approx 1.43\).",
  r"\(1 - \Phi(1.43) = 1 - 0.9236\)."],
 r"\(\approx 0.076\)","standardizing",3)
add("continuous","medium","The 95th percentile",
 r"\(X\sim N(50, 25)\). Find \(c\) such that \(P(X < c) = 0.95\).",
 [r"Reverse lookup: which z has Φ(z) = 0.95?"],
 [r"\(\Phi(z) = 0.95 \Rightarrow z \approx 1.645\).",
  r"\(c = 50 + 5(1.645)\)."],
 r"\(c \approx 58.2\)","reverse z lookup",3)
add("continuous","hard","Square of a uniform",
 r"\(X\sim\text{Unif}(0,1)\) and \(Y = X^2\). Find the CDF and density of \(Y\).",
 [r"Start from the CDF: \(P(Y\le y) = P(X^2 \le y)\).",r"Differentiate to get the density."],
 [r"For \(0\le y\le1\): \(F_Y(y) = P(X\le\sqrt y) = \sqrt y\).",
  r"\(f_Y(y) = \dfrac{1}{2\sqrt y}\) on \((0,1]\)."],
 r"\(F_Y(y)=\sqrt y,\ f_Y(y)=\tfrac{1}{2\sqrt y}\)","CDF method",5)

# ── CLT ────────────────────────────────────────────────────
add("clt","medium","100 die rolls",
 r"Roll a fair die 100 times. Approximate the probability the total is at least 370.",
 [r"One roll: μ = 3.5, σ² = 35/12.",r"The total is integer-valued: continuity correction."],
 [r"Sum: mean \(350\), variance \(100\cdot\tfrac{35}{12}\approx291.7\), SD \(\approx17.08\).",
  r"\(P(S\ge370)\approx P(Y\ge369.5)\), \(z = 19.5/17.08 \approx 1.14\).",
  r"\(1-\Phi(1.14) = 1 - 0.8729\)."],
 r"\(\approx 0.127\)","CLT + continuity correction",6)
add("clt","easy","400 coin flips",
 r"Flip a fair coin 400 times. Approximate the probability of between 190 and 210 heads, inclusive.",
 [r"μ = np, σ² = np(1−p).",r"Widen both ends by ½."],
 [r"\(\mu = 200,\ \sigma = \sqrt{100} = 10\).",
  r"\(P(189.5\le Y\le210.5)\): \(z = \pm1.05\).",
  r"\(2\Phi(1.05) - 1 = 2(0.8531) - 1\)."],
 r"\(\approx 0.706\)","CLT + continuity correction",5)
add("clt","medium","Service times",
 r"36 customers’ service times are independent Exp with mean 5 minutes. Approximate the probability the total is under 160 minutes.",
 [r"Exp with mean 5 has variance 25.",r"Continuous pieces: no continuity correction."],
 [r"Sum: mean \(36\cdot5 = 180\), variance \(36\cdot25 = 900\), SD 30.",
  r"\(z = (160-180)/30 \approx -0.67\).",
  r"\(\Phi(-0.67) = 1 - 0.7486\)."],
 r"\(\approx 0.251\)","CLT",5)
add("clt","hard","How many rolls for accuracy?",
 r"How many die rolls \(n\) are needed so that the average is within 0.1 of 3.5 with probability at least 0.95 (by the CLT)?",
 [r"\(\bar X \approx N(3.5,\ \sigma^2/n)\) with \(\sigma^2 = 35/12\).",r"Two-sided 95% ⇒ z = 1.96."],
 [r"Need \(\dfrac{0.1\sqrt n}{\sigma}\ge1.96\).",
  r"\(n \ge \dfrac{1.96^2\cdot(35/12)}{0.01}\approx1120.5\).",
  r"Round up."],
 r"\(n = 1121\)","CLT sample size",6)
add("clt","easy","An average above 11",
 r"64 independent measurements each have mean 10 and variance 16. Approximate the probability their average exceeds 11.",
 [r"The average has variance σ²/n."],
 [r"\(\bar X\approx N(10, 16/64)\), SD \(= 0.5\).",
  r"\(z = (11-10)/0.5 = 2\), so \(1-\Phi(2)\)."],
 r"\(\approx 0.0228\)","CLT for the average",3)

# ── Joint ──────────────────────────────────────────────────
add("joint","easy","A 2×2 joint table",
 r"\(p(0,0)=0.2,\ p(0,1)=0.1,\ p(1,0)=0.3,\ p(1,1)=0.4\). Find the marginals of \(X\) and \(Y\), decide if they’re independent, and find \(\mathrm{Cov}(X,Y)\).",
 [r"Marginals: sum rows / columns.",r"Independence: every cell = product of its marginals."],
 [r"\(p_X(0)=0.3,\ p_X(1)=0.7\); \(p_Y(0)=0.5,\ p_Y(1)=0.5\).",
  r"\(p(0,0)=0.2 \ne 0.3\cdot0.5\): dependent.",
  r"\(E[XY] = 0.4\), \(E[X]E[Y] = 0.7\cdot0.5 = 0.35\), so Cov \(= 0.05\)."],
 r"Dependent; Cov = 0.05","joint PMF",4)
add("joint","medium","Below the diagonal",
 r"\((X,Y)\) has joint density \(f(x,y) = x+y\) on the unit square. Verify it integrates to 1, find \(f_X(x)\), and find \(P(X+Y\le1)\).",
 [r"Marginal: integrate out \(y\).",r"For the region, inner limits \(0\le y\le 1-x\)."],
 [r"\(\int_0^1\!\int_0^1 (x+y)\,dy\,dx = \int_0^1 (x+\tfrac12)dx = 1\). ✓",
  r"\(f_X(x) = x + \tfrac12\) on \([0,1]\).",
  r"\(\int_0^1\!\int_0^{1-x}(x+y)\,dy\,dx = \int_0^1 \tfrac{1-x^2}{2}dx = \tfrac13\)."],
 r"\(f_X = x+\tfrac12\); \(P = \tfrac13\)","double integral",7)
add("joint","medium","Y more than twice X",
 r"\(X, Y\) are independent Unif(0,1). Find \(P(Y > 2X)\).",
 [r"Joint density is 1 on the square, so probability = area.",r"Sketch the region above the line y = 2x."],
 [r"For fixed \(x\in[0,\tfrac12]\), \(y\) runs from \(2x\) to 1; for \(x>\tfrac12\) it’s empty.",
  r"\(\int_0^{1/2}(1-2x)\,dx = \tfrac12 - \tfrac14\)."],
 r"\(\tfrac14\)","joint uniform region",4)
add("joint","easy","Roll, then flip",
 r"Roll a fair die to get \(N\), then flip \(N\) fair coins. What is the expected number of heads?",
 [r"Condition on N (law of total expectation)."],
 [r"\(E[H\mid N=n] = n/2\).",
  r"\(E[H] = E[N]/2 = 3.5/2\)."],
 r"\(1.75\)","law of total expectation",3)
add("joint","hard","Two heads in a row",
 r"Flip a fair coin until you get two heads in a row. What is the expected number of flips?",
 [r"Track states: “no progress” and “just saw one H.”",r"Write an equation for each state’s expected remaining flips."],
 [r"Let \(a\) = expected flips from scratch, \(b\) = from “last flip was H.”",
  r"\(a = 1 + \tfrac12 b + \tfrac12 a\) and \(b = 1 + \tfrac12\cdot0 + \tfrac12 a\).",
  r"From the first: \(a = 2 + b\). Substitute: \(b = 1 + \tfrac12(2+b) \Rightarrow b = 4\), \(a = 6\)."],
 r"\(6\)","recursive expectation",7)
add("joint","medium","A uniform inside a uniform",
 r"\(X\sim\text{Unif}(0,1)\), and given \(X=x\), \(Y\sim\text{Unif}(0,x)\). Find \(f_{X,Y}\) and \(E[Y]\).",
 [r"Joint = marginal × conditional.",r"E[Y | X = x] is a midpoint."],
 [r"\(f_{X,Y}(x,y) = 1\cdot\tfrac1x = \tfrac1x\) for \(0<y<x<1\).",
  r"\(E[Y\mid X=x] = x/2\), so \(E[Y] = E[X]/2 = \tfrac14\)."],
 r"\(f=\tfrac1x\) on \(0<y<x<1\); \(E[Y]=\tfrac14\)","conditional density + LTE",5)

# ── Tail bounds ────────────────────────────────────────────
add("bounds","easy","Class sizes",
 r"The average class size at a school is 30. Bound the fraction of classes with at least 90 students.",
 [r"Only the mean is known, and sizes are ≥ 0."],
 [r"Markov: \(P(X\ge90)\le\tfrac{30}{90}\)."],
 r"\(\le \tfrac13\)","Markov",2)
add("bounds","medium","Chebyshev both ways",
 r"\(X\) has mean 50 and variance 25. Bound \(P(|X-50|\ge15)\), and give a lower bound on \(P(40<X<60)\).",
 [r"Chebyshev: Var / t².",r"The second is the complement of a deviation of at least 10."],
 [r"\(P(|X-50|\ge15)\le\tfrac{25}{225} = \tfrac19\).",
  r"\(P(|X-50|\ge10)\le\tfrac{25}{100}\), so \(P(40<X<60)\ge\tfrac34\)."],
 r"\(\le\tfrac19\); \(\ge\tfrac34\)","Chebyshev",4)
add("bounds","medium","Chernoff for 1000 flips",
 r"Flip a fair coin 1000 times. Use the Chernoff bound from the exam sheet, \(P(|X-\mu|\ge\delta\mu)\le e^{-\delta^2\mu/4}\) for \(\delta\in[0,1]\), to bound the probability of at least 600 heads.",
 [r"μ = 500. At least 600 heads means X − μ ≥ 100 = δμ.", r"The one-sided event is contained in the two-sided one."],
 [r"\(\delta = 100/500 = 0.2\), which is in \([0,1]\).",
  r"\(P(X\ge600)\le P(|X-500|\ge100)\le e^{-0.2^2\cdot500/4} = e^{-5}\)."],
 r"\(\le e^{-5}\approx0.0067\)","Chernoff",4)
add("bounds","easy","Union bound on servers",
 r"50 servers each fail on a given day with probability 0.002. Bound the probability at least one fails, without assuming independence. If they are independent, what is the exact value?",
 [r"Union bound needs no independence."],
 [r"Union bound: \(\le 50\cdot0.002 = 0.1\).",
  r"Independent: \(1 - 0.998^{50}\approx0.0953\)."],
 r"\(\le0.1\); exact \(\approx0.095\)","union bound",3)
add("bounds","hard","Three bounds, one tail",
 r"\(X\sim\text{Bin}(100, 0.5)\). Bound \(P(X\ge75)\) with Markov, Chebyshev and the exam sheet's Chernoff bound \(P(|X-\mu|\ge\delta\mu)\le e^{-\delta^2\mu/4}\). Which is tightest?",
 [r"μ = 50, Var = 25.",r"Chebyshev and Chernoff: bound the one-sided event by the two-sided one."],
 [r"Markov: \(50/75 \approx 0.667\).",
  r"Chebyshev: \(P(|X-50|\ge25)\le 25/625 = 0.04\).",
  r"Chernoff: \(\delta = 25/50 = 0.5\), \(e^{-0.25\cdot50/4} = e^{-3.125}\approx0.044\).",
  r"Chebyshev wins here by a hair. Chernoff only pulls ahead for larger \(\mu\) or \(\delta\)."],
 r"\(0.667,\ 0.04,\ 0.044\); Chebyshev is tightest","comparing bounds",6)

# ── MLE ────────────────────────────────────────────────────
add("mle","easy","Bernoulli MLE",
 r"In 10 independent trials you see 7 successes. Find the MLE of the success probability \(p\).",
 [r"\(\ln L = 7\ln p + 3\ln(1-p)\).",r"Chain rule on \(\ln(1-p)\) gives a minus sign."],
 [r"\(\tfrac{d}{dp}\ln L = \tfrac7p - \tfrac3{1-p} = 0\).",
  r"\(7(1-p) = 3p \Rightarrow p = 0.7\)."],
 r"\(\hat p = 0.7\)","MLE recipe",3)
add("mle","medium","Geometric MLE",
 r"Four independent Geo(\(p\)) samples (trials until first success) are 3, 1, 4, 2. Find the MLE of \(p\).",
 [r"\(P(x;p) = (1-p)^{x-1}p\).",r"Terms without i become n×; keep \(\sum x_i\)."],
 [r"\(\ln L = n\ln p + \left(\sum x_i - n\right)\ln(1-p)\).",
  r"Derivative: \(\tfrac np - \tfrac{\sum x_i - n}{1-p} = 0 \Rightarrow \hat p = n/\sum x_i\).",
  r"\(\hat p = 4/10\)."],
 r"\(\hat p = 0.4\)","MLE recipe",5)
add("mle","medium","Exponential MLE",
 r"Waiting times 2.0, 0.5, 1.5, 4.0 come from Exp(\(\lambda\)). Find the MLE of \(\lambda\).",
 [r"\(L = \lambda^n e^{-\lambda\sum x_i}\)."],
 [r"\(\ln L = n\ln\lambda - \lambda\sum x_i\).",
  r"\(\tfrac n\lambda - \sum x_i = 0 \Rightarrow \hat\lambda = n/\sum x_i = 4/8\)."],
 r"\(\hat\lambda = 0.5\)","MLE recipe",4)
add("mle","hard","A power-law density",
 r"\(X_1,\dots,X_n\) are i.i.d. with density \(f(x;\theta) = \theta x^{\theta-1}\) on \((0,1)\), \(\theta>0\). Find the MLE of \(\theta\).",
 [r"\(\ln f = \ln\theta + (\theta-1)\ln x\).",r"\(\sum \ln x_i\) is a constant when differentiating."],
 [r"\(\ln L = n\ln\theta + (\theta-1)\sum\ln x_i\).",
  r"\(\tfrac n\theta + \sum\ln x_i = 0\).",
  r"\(\hat\theta = -n/\sum\ln x_i\) (positive, since each \(\ln x_i<0\))."],
 r"\(\hat\theta = -\dfrac{n}{\sum_i \ln x_i}\)","MLE recipe",6)
add("mle","hard","Uniform(0, θ)",
 r"Samples 2.3, 4.1, 0.7 come from Unif(0, \(\theta\)). Find the MLE of \(\theta\). Is it unbiased?",
 [r"Write L(θ). For which θ is it zero?",r"No derivative here: L is decreasing where it’s positive."],
 [r"\(L(\theta) = \theta^{-3}\) if \(\theta\ge\max x_i\), else 0.",
  r"Decreasing in θ, so the max is at the smallest allowed θ: \(\hat\theta = \max x_i = 4.1\).",
  r"\(E[\max] = \tfrac{n}{n+1}\theta < \theta\): biased low."],
 r"\(\hat\theta = 4.1\); biased","MLE at a boundary",5)
add("mle","easy","Poisson MLE",
 r"Daily counts 0, 2, 1, 3, 4 come from Poi(\(\lambda\)). Find the MLE of \(\lambda\).",
 [r"The Poisson MLE is the sample mean."],
 [r"\(\ln L = -n\lambda + \left(\sum x_i\right)\ln\lambda - \sum\ln x_i!\).",
  r"\(-n + \sum x_i/\lambda = 0 \Rightarrow \hat\lambda = \bar x = 10/5\)."],
 r"\(\hat\lambda = 2\)","MLE recipe",3)
add("mle","medium","Normal variance, known mean",
 r"\(X_1,\dots,X_n\sim N(0,\sigma^2)\) with the mean known to be 0. Find the MLE of \(\sigma^2\).",
 [r"Treat \(v=\sigma^2\) as the variable.",r"\(\tfrac{d}{dv}\tfrac1v = -\tfrac1{v^2}\)."],
 [r"\(\ln L = -\tfrac n2\ln(2\pi v) - \tfrac{1}{2v}\sum x_i^2\).",
  r"\(-\tfrac n{2v} + \tfrac{1}{2v^2}\sum x_i^2 = 0\).",
  r"\(\hat v = \tfrac1n\sum x_i^2\)."],
 r"\(\hat\sigma^2 = \tfrac1n\sum x_i^2\)","MLE recipe",5)

# ── Markov chains ──────────────────────────────────────────
add("markov","easy","Two steps of a weather chain",
 r"Sunny → sunny 0.9, sunny → rainy 0.1; rainy → sunny 0.5, rainy → rainy 0.5. It’s sunny today. What is the probability it is sunny in 2 days?",
 [r"q(1) = first row of M.",r"Each new entry = old row · column."],
 [r"\(q(1) = [0.9,\ 0.1]\).",
  r"\(q(2)_{\text{sunny}} = 0.9(0.9) + 0.1(0.5)\)."],
 r"\(0.86\)","stepping a chain",3)
add("markov","medium","Stationary weather",
 r"For the weather chain above, find the stationary distribution.",
 [r"Balance one state, then normalize.",r"Flow out of sunny = flow into sunny."],
 [r"\(0.1\pi_S = 0.5\pi_R \Rightarrow \pi_S = 5\pi_R\).",
  r"\(\pi_S + \pi_R = 1 \Rightarrow \pi_R = \tfrac16,\ \pi_S = \tfrac56\)."],
 r"\(\pi = \left(\tfrac56,\ \tfrac16\right)\)","stationary distribution",4)
add("markov","medium","A lazy three-state chain",
 r"\(M = \begin{pmatrix}0.5&0.5&0\\0.25&0.5&0.25\\0&0.5&0.5\end{pmatrix}\). Find the stationary distribution.",
 [r"Write π₂ and π₃ in terms of π₁."],
 [r"State 1 balance: \(\pi_1 = 0.5\pi_1 + 0.25\pi_2 \Rightarrow \pi_2 = 2\pi_1\).",
  r"By symmetry \(\pi_3 = \pi_1\).",
  r"\(\pi_1 + 2\pi_1 + \pi_1 = 1 \Rightarrow \pi_1 = \tfrac14\)."],
 r"\(\pi = \left(\tfrac14,\tfrac12,\tfrac14\right)\)","stationary distribution",5)
add("markov","hard","A walk that never settles",
 r"A random walk on the path graph 1 — 2 — 3 moves to a uniformly random neighbor each step. Find its stationary distribution. Does \(q(t)\) converge to it from state 1?",
 [r"π ∝ degree for random walks on undirected graphs.",r"Look at which states you can be in at even vs odd times."],
 [r"Degrees 1, 2, 1 ⇒ \(\pi = \left(\tfrac14,\tfrac12,\tfrac14\right)\).",
  r"From state 1 you’re at state 2 at every odd time and at 1 or 3 at even times.",
  r"The chain is periodic (period 2), so \(q(t)\) oscillates and doesn’t converge, even though π exists."],
 r"\(\pi=(\tfrac14,\tfrac12,\tfrac14)\); no convergence (periodic)","fundamental theorem conditions",5)
add("markov","hard","Gambler’s ruin, small",
 r"A walk on \(\{0,1,2,3\}\) starts at 1 and moves ±1 with probability ½ each, stopping when it hits 0 or 3. Find the probability it reaches 3 first, and the expected number of steps.",
 [r"Let \(p_k\) = P(reach 3 first from k). Condition on the first step.",r"Same idea for expected steps \(e_k\), with \(e_0=e_3=0\)."],
 [r"\(p_1 = \tfrac12p_2\), \(p_2 = \tfrac12p_1 + \tfrac12\). Solve: \(p_1 = \tfrac13\).",
  r"\(e_1 = 1+\tfrac12e_2\), \(e_2 = 1+\tfrac12e_1\). Solve: \(e_1 = 2\)."],
 r"\(\tfrac13\); 2 steps","first-step analysis",6)

os.makedirs(os.path.join(os.path.dirname(__file__), "..", "data"), exist_ok=True)
def _e(v):
    return v.replace('<', '&lt;') if isinstance(v, str) else [_e(x) for x in v] if isinstance(v, list) else v
P = [{k: _e(v) if k in ('statement','answer','hints','steps') else v for k, v in p.items()} for p in P]
out = dict(topics=[dict(id=t, name=n, mark=m) for t, n, m in TOPICS], problems=P)
with open(os.path.join(os.path.dirname(__file__), "..", "data", "problems.json"), "w") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(len(P), "problems;", {t: sum(p["topic"] == t for p in P) for t, _, _ in TOPICS})
