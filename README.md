Upgrade possible :
- multithreading / multiprocessing (necessite de mettre en place de la lecture concurrente sur le csv ou de dispatcher entre plusieurs workers le traitement)
- passer en Cython (permet d'augmenter la vitesse)
- ecrire direct dans un fichier en ram et stream en parallere sur la bdd pour meilleurs gestion de la RAM
- ajout de monitoring
- ajout de logs