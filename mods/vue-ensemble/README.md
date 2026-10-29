# vue-ensemble

Panneau Claude à côté du chat pour la chaîne Under the Hood. Il relit `origin/main` du clone local de shorts-factory toutes les 5 minutes (bouton « Actualiser » et commande `/vue` en plus) et affiche : ce qui attend h (`episodes/A_FAIRE_H.md`), les épisodes en cours avec leur étape (`episodes/<id>/statut.json`), les prochaines publications en heure de Paris, les derniers publiés, les stats relevées (`production/suivi_shorts.csv`) et les dernières entrées du journal si le fichier est présent.

Installation dans l'app Claude (onglet Code) : + à côté du champ de saisie, Plugins, Add marketplace `Snipercomplice/shorts-factory`, puis Add plugin `vue-ensemble`. En terminal : `claude plugin install vue-ensemble --marketplace Snipercomplice/shorts-factory`.

Réglages : `depot` (clone lu ; vide = dossier de la session s'il contient `episodes/CATALOGUE.md`, sinon `~/shorts-voix-test/tournee`) et `journal` (chemin de journal.md). Le panneau ne lance jamais `git fetch` : c'est la tournée du Mac qui tient `origin/main` à jour.
