import pandas
import numpy
from typing import List, Dict, Any, Optional

from PipLine_V1.Erreur_FER import FerError
from PipLine_V1.Constantes import (col_Min_Tra, col_Mag)

class FER:
    """
        Conteneur central des données du projet FER.

        Un objet `FER` regroupe trois tableaux (DataFrames pandas) :
        - `chimie` : concentrations chimiques (éléments majeurs et traces) ;
        - `spatial` : coordonnées spatiales des échantillons (easting, northing) ;
        - `metha` : métadonnées descriptives (site, commune, datation, etc.).

        Il mémorise également les prétraitements appliqués aux données
        chimiques : le type de normalisation par substitution et, le cas
        échéant, la transformation log-ratio ainsi que ses dénominateurs.

    """

    def __init__(self,
                 df_chimie: pandas.DataFrame,                       # Données chimiques (éléments majeurs et traces).
                 df_spatial: pandas.DataFrame,                      # Coordonnées spatiales (easting, northing).
                 df_metha: pandas.DataFrame,                        # Métadonnées (context_name, typology, etc.).
                 substitution_normalisation: Optional[str] = None,  # Type de normalisation appliquée (None, "Completion_Simple", etc.).
                 transformation_lr: Optional[str] = None,           # Type de transformation log-ratio appliquée (None, "clr", etc).
                 liste_denominateurs: Optional[List[str]] = None,   # Liste des colonnes utilisées comme dénominateurs.
                 ):
        """
            Stocke les données et l'état des traitements.
            et assure la cohérence des traitements. Ex: des dénominateurs sans
            transformation log-ratio n'ont pas de sens -> erreur immédiate.
        """

        self.chimie = df_chimie.astype("float32")
        self.spatial = df_spatial.astype("float32")
        self.metha = df_metha
        self.substitution_normalisation = substitution_normalisation

        if transformation_lr is None and liste_denominateurs is not None:
            raise FerError(
                f"liste_denominateurs = {liste_denominateurs} est non 'None' alors que transformation_lr = {transformation_lr}"
            )
        self.transformation_lr = transformation_lr
        self.liste_denominateurs = liste_denominateurs

    @classmethod
    def from_chemin_fer(cls,
                    chemin: str,
                    substitution_normalisation: Optional[str] = None,
                    transformation_lr: Optional[str] = None,
                    liste_denominateurs: Optional[List[str]] = None
                        ) -> FER :
        """
            Constructeur alternatif : lit un fichier CSV ou XLSX, uniformise
            les noms de colonnes en minuscules, découpe le tableau en quatre :
            - chimie : éléments majeurs (x 10 000 pour passer de % à ppm)
             + éléments traces ;
            - spatial : easting / northing ;
            - chimie_quali : LOI et isotopes ;
            - metha : context_name, identifiants, références, etc.

            Lève
        -----

        FerError
            Si une colonne attendue est absente du fichier
            (organisation du fichier non conforme) ou si les paramètres
            de transformation log-ratio sont incohérents.
        """

        type_fichier = chemin.rsplit('.', 1)[-1]
        if type_fichier == "csv":
            df = pandas.read_csv(chemin)

        if type_fichier == "xlsx":
            df = pandas.read_excel(chemin)

        df.columns = df.columns.str.lower()

        try:
            # On a enlevé 'cl' car absent des données d'Alexandre, ne pas oublier de le rajouter au besoin
            # On a enlevé ['c', 'se', 'ru', 'ag', 'te', 'tl'] car absent des données d'Alexandre, ne pas oublier de le rajouter au besoin

            df_chimie = pandas.concat([df[col_Mag] * 10000, df[col_Min_Tra]], axis=1)
            df_spatial = df[['northing', 'easting']]
            df_metha = df[['classe', "contexte", 'commune', 'site', 'secteur', 'qualificatif', 'echantillon', "datation", "structure", "us"]]

        except KeyError as e:
            raise FerError(f"Erreur dans l'organisation du fichier, abesnce de la colone {e}")

        if transformation_lr is None and liste_denominateurs is not None:
            raise FerError(
                f"liste_denominateurs = {liste_denominateurs} est non 'None' alors que transformation_lr = {transformation_lr}"
            )

        return cls(df_chimie, df_spatial, df_metha, substitution_normalisation, transformation_lr, liste_denominateurs)
