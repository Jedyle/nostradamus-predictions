# Nostradamus : registre public des prévisions

Prévisions probabilistes produites chaque jour par un système automatique (modèles Claude,
recherche web, ensemble de prévisionnistes calibré), publiées **avant** de connaître l'issue.
Priorités : France, Italie, Russie. Mise à jour : 2026-12-14.

**Score de Brier moyen (moyenne sur la durée de vie de chaque question ; 0 = parfait, plus bas = mieux) : aucune question résolue pour l'instant.**

## Questions ouvertes
| Question | Prévision actuelle | Clôture | Mise à jour |
|---|---|---|---|
| À quelle date se tiendra le premier tour de l'élection présidentielle française de 2027 ? | 11 avril 2027 63% · 18 avril 2027 35% · Autre date 2% | 2027-02-15 | 2026-12-14 |
| Quelle sera la croissance du PIB réel de l'Italie en 2026 selon la première estimation annuelle de l'ISTAT ? | < 0 % 1% · 0 % à 0,5 % exclus 3% · 0,5 % à 1 % exclus 46% · >= 1 % 50% | 2027-03-31 | 2026-12-14 |
| Sébastien Lecornu sera-t-il toujours Premier ministre le 31 mars 2027 ? | Yes 91% · No 9% | 2027-03-31 | 2026-12-14 |
| Marine Le Pen figurera-t-elle sur la liste officielle des candidats à l'élection présidentielle de 2027 ? | Yes 85% · No 15% | 2027-04-05 | 2026-12-14 |
| L'Assemblée nationale sera-t-elle dissoute avant le premier tour de l'élection présidentielle de 2027 ? | No 97% · Yes 3% | 2027-04-18 | 2026-12-14 |
| Quel candidat arrivera en tête du premier tour de l'élection présidentielle française de 2027 ? | Candidat du RN (Marine Le Pen ou Jordan Bardella) 85% · Jean-Luc Mélenchon 7% · David Lisnard 6% · Édouard Philippe 1% | 2027-04-30 | 2026-12-14 |
| Quel score obtiendra le candidat du Rassemblement national au premier tour de la présidentielle 2027 ? | < 25 % 8% · 25 % à 30 % exclus 36% · 30 % à 35 % exclus 45% · >= 35 % 12% | 2027-04-30 | 2026-12-14 |
| Jean-Luc Mélenchon sera-t-il qualifié pour le second tour de l'élection présidentielle de 2027 ? | No 52% · Yes 48% | 2027-04-30 | 2026-12-14 |
| Quel sera le taux de participation au premier tour de l'élection présidentielle de 2027 ? | < 70 % 3% · 70 % à 75 % exclus 30% · 75 % à 80 % exclus 52% · >= 80 % 15% | 2027-04-30 | 2026-12-14 |
| Une motion de censure sera-t-elle adoptée par l'Assemblée nationale entre le 15 décembre 2026 et le 30 avril 2027 ? | No 95% · Yes 5% | 2027-04-30 | 2026-12-14 |
| Qui sera élu président de la République française en 2027 ? | Candidat du RN (Marine Le Pen ou Jordan Bardella) 53% · David Lisnard 25% · Autre candidat 9% · Édouard Philippe 5% | 2027-05-15 | 2026-12-14 |
| La BCE aura-t-elle modifié son taux de dépôt entre le 1er janvier et le 30 juin 2027 ? | Yes 65% · No 35% | 2027-06-30 | 2026-12-14 |
| Le taux de chômage en France (BIT, France hors Mayotte) publié par l'INSEE pour le T2 2027 sera-t-il supérieur ou égal à 7,5 % ? | Yes 96% · No 4% | 2027-08-31 | 2026-12-14 |

## Questions résolues
| Question | Issue | Brier final | Brier moyen sur la durée |
|---|---|---|---|
| — | | | |

## Vérifier que rien n'a été réécrit
`ledger.jsonl` ne fait que s'allonger : 28 événements, dernière empreinte `18799074eaf33a33…`.
Chaque ligne contient `hash = sha256(prev + événement canonique)` : modifier ou supprimer une
ligne passée casse toutes les empreintes suivantes. L'historique git horodate chaque ajout.
Une prévision n'est prouvée antérieure à l'issue qu'à partir de la date du commit qui l'ajoute.
Vérification : `python3 verify.py`.
