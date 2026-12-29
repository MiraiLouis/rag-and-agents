# RAG and agents

Comparaison de systèmes RAG et d'agents pour rechercher des informations
dans un corpus de documents et répondre à des questions.

## Systèmes comparés

Le même LLM est utilisé partout.

| Système | Fonctionnement |
|---|---|
| Sans document | Le LLM répond de mémoire, sert de référence |
| RAG | Une seule recherche vectorielle, puis réponse |
| GraphRAG sans LLM | Graphe construit à partir des titres et des entités communes aux passages |
| GraphRAG avec LLM | Graphe d'entités et de relations extrait par un LLM |
| Agent lexical | Plusieurs recherches par mots-clés (BM25) |
| Agent vectoriel | Plusieurs recherches vectorielles |
| Agent + graphe | Parcourt le graphe, cherche par vecteurs et lit les documents |

GraphRAG avec LLM est testé sur le corpus de 10 000 passages uniquement, car
le LLM doit lire chaque passage pour construire le graphe. La comparaison avec
la version sans LLM montre si ce coût de préparation est justifié.

## Cas étudiés

Cas de base : 2 documents à croiser, 100 000 passages, texte organisé.
On fait varier un seul axe à la fois :

| Axe | Valeurs |
|---|---|
| Documents à croiser | 1, 2, 3 ou plus |
| Taille du corpus | 10 000, 100 000, 500 000 passages |
| Organisation | avec titres et sections, texte brut en vrac |
| Images (phase 2) | sans, avec |

### Corpus bonus : un univers de roman

Environ 400 notes privées, reliées entre elles à la main. Leur contenu n'est
pas publié. Ce corpus sert à deux choses :

- tester les systèmes sur des informations que le LLM n'a pas pu apprendre
- comparer le graphe construit automatiquement aux liens écrits par l'auteur

## Mesures

Pour chaque cas étudié :

- **Coût** : tokens, appels au LLM et temps de calcul par question
- **Préparation** : temps et tokens nécessaires pour indexer le corpus
- **Vitesse** : latence médiane et p95
- **Qualité de la récupération** : part des bons documents retrouvés
- **Qualité de la génération** : exactitude par rapport à la réponse attendue

Sur le cas de base uniquement :

- **Passage à l'échelle** : questions traitées par minute et latence avec
  1, 4 et 8 utilisateurs simultanés

## Prédictions (avant toute mesure)

- **RAG** : le plus efficace quand la question est explicite, qu'il y a peu de
  documents à croiser et que le corpus est petit.
- **GraphRAG** : peut battre le RAG dès 2 documents à croiser, mais reste
  derrière l'agent, surtout quand celui-ci peut interroger le graphe.
- **Agent** : plus précis, mais plus coûteux dès les cas les plus simples.
  Dans une entreprise, le coût grimpe avec le nombre d'employés : il faudra
  plus de GPU ou un plus gros budget d'API qu'avec un RAG.
