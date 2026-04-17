from .engine.partie import Partie
from .engine.joueur import Joueur
from .engine.Jeton import JetonRuine
from .engine.Jeton import PileJeton
from .engine.Jeton import Forme
from .engine.joueur import Case
from .engine.joueur import Plateau
from .engine.exception import ( PileCompleteError,
                                CaseError,
                                PlateauError,
                                JoueurError,
                                ChangementDirectionError,
                                MancheError,
)

#Pour exécuter les test il faut utiliser python -m src.test

#test de la création de jeton et leur affichage
jeton_ruine=JetonRuine(Forme.CARRE, 5)
jeton_ruine1=JetonRuine(Forme.TRIANGLE, 2)
jeton_ruine2=JetonRuine(Forme.TRIANGLE, 0)
jeton_ruine3=JetonRuine(Forme.TRIANGLE, 1)

print(jeton_ruine.revele)
jeton_ruine.reveler()
jeton_ruine2.reveler()
print(jeton_ruine.revele)
print(jeton_ruine)

#création et affichage de pille
pile=PileJeton([jeton_ruine,jeton_ruine1])
print(pile)
pile.ajouter_jeton(jeton_ruine3)
pile.reveler()
print(pile)

#création et affichage de case
case=Case(None)
case.poser_contenu(jeton_ruine)
print(case)
case.poser_jeton_blanc()
print(case)
case.retirer_jeton_blanc()
print(case)
print(case.contient_pile)
case1=Case(pile)
print(case1)
case2=Case(jeton_ruine2)
case3=Case(jeton_ruine3)
print(case2)
print(case3)

#création et affichage de plateau
plateau=Plateau.creer_plateau_initial()
plateau.reveler()
print(plateau)
print(plateau.nb_cases)

# Créer une partie avec 2 joueurs
partie = Partie([Joueur("rouge"), Joueur("bleu")])

# Lancer la partie version console
partie.jouer()
