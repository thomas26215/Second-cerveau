---
type: concept
matiere: Évaluation de programmes
theme: Problèmes NP-complets
cours: "[[Fiche 4 - Problèmes NP-complets classiques et stratégies (TD 8)]]"
td: 8
resume: "Pseudo-polynomial, 2 contre 3, heuristique contre approximation, version décisionnelle, (n − 1)!/2, χ(G), plus proche voisin"
liens: ["[[Complexité pseudo-polynomiale]]", "[[Frontière entre 2 et 3]]", "[[Quatre stratégies face à un problème NP-difficile]]", "[[Nombre de candidats du TSP et du sac à dos]]", "[[Pièges de P et NP]]"]
tags: [evalprog, concept, hors-cours, revision, piege-qcm]
---
- **Pseudo-polynomial n'est pas polynomial.** $O(nW)$ a l'air polynomial, mais $W$ peut être exponentiel en son nombre de bits. Le sac à dos reste NP-complet.
- **2 contre 3.** 2-SAT et 2-COLORATION sont dans P. 3-SAT et 3-COLORATION sont NP-complets. Ne pas les confondre dans un QCM.
- **Heuristique ou approximation.** Seule l'approximation donne une garantie sur la qualité (un ratio prouvé). Recuit simulé, algorithmes génétiques et recherche tabou n'en donnent pas.
- **NP concerne la version décisionnelle.** Pour montrer « dans NP », on reformule en oui/non avec un seuil (coût $\leq k$, valeur $\geq V$).
- **Compter les tours du TSP.** On fixe le départ et on divise par 2 pour le sens de parcours : $(n-1)!/2$, pas $n!$.
- **Une $k$-coloration avec $k = n$ est triviale.** La vraie question est le plus petit $k$ possible, $\chi(G)$, et c'est NP-difficile.
- **Le plus proche voisin a trouvé l'optimum par chance** sur le TSP à 4 villes. En général, il peut donner un tour bien plus long que l'optimum.
