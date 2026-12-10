class FerError(Exception):
    """
        Exception personnalisée du projet FER (package PipLine_V1).

        Elle est levée lorsqu'une erreur propre au traitement des données FER
        est rencontrée, par exemple :
        - une incohérence entre les paramètres de transformation log-ratio ;
        - une colonne attendue absente dans le fichier d'entrée.

        Elle hérite de la classe de base `Exception` afin de pouvoir être
        capturée distinctement des erreurs génériques de Python.
    """
    pass