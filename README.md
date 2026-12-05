# GATE DA 2027 - prep + from-scratch builds

Exam: 6-21 Feb 2027 (DA date not announced yet - plan as if 6 Feb).
Targets for 2027: floor = qualify (2026 General cutoff: 26.4) | strong = 35-45 | 60+ = the GATE 2028 goal.

## The loop (every concept)
1. Guess (2-5 min) - being wrong is fine
2. Worked example - see it solved, ideally visual
3. Code it - simulate / compute in this repo
4. Rule - now read the formal version, add one line to notes/<subject>_ideas.md
5. PYQs, notes closed - log every miss in error_log.md
6. Next day: redo yesterday's misses without looking

## Weekly map
| Week | GATE core | Build it | DSA (write code) |
|---|---|---|---|
| Dec 7-13 | Probability & Stats | Bayes sim, CLT sim, naive Bayes | Arrays, hashing |
| Dec 14-20 | Linear Algebra + Calculus | PCA via SVD, gradient descent | Two pointers, sorting |
| Dec 21-27 | ML | LinReg/LogReg, kNN, k-means, tiny MLP (NumPy) | Trees, recursion |
| Dec 28-Jan 3 | DBMS | SQLite schema + queries for own tool idea | Graphs: BFS/DFS |
| Jan (weekends) | AI + mocks | A*, minimax | Graph problems |
| Jan 18-Feb 5 | Mocks (NPTEL Sat/Sun 2-5 PM) + weak spots | - | - |
If behind, protect this order: Prob > LinAlg > ML > DBMS > PDSA > Calc > AI. Never drop General Aptitude (20 min/day).

## Folders
- papers/ - official DA papers + keys 2024-26, 2027 syllabus (from gate2027.iitm.ac.in/download)
- prob/ linealg/ calc/ ml/ dbms/ pdsa/ ai/ - builds, one file per concept
- notes/ - one-page "ideas" sheet per subject (what questions hinge on)
- error_log.md - every miss, with why

## Resources
- Official papers: https://gate2027.iitm.ac.in/download
- NPTEL GATE portal (free mocks, PYQ video solutions): https://gate.nptel.ac.in
- Seeing Theory (probability, visual): https://seeing-theory.brown.edu
- ISL with Python (free PDF, ML section): https://www.statlearning.com
- Coursera (uni access): Mathematics for ML & Data Science (DeepLearning.AI) - pick modules, not whole courses
- GATE Overflow topic tags for extra PYQs: https://gateoverflow.in
