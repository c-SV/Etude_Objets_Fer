import matplotlib.pyplot as plt
import pandas
import seaborn as sns
from matplotlib.colors import rgb_to_hsv, hsv_to_rgb, to_rgb
import json
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
import copy
import cartopy.feature as cfeature
from shapely.ops import unary_union
from shapely.geometry import Polygon as ShapelyPolygon
import cartopy
import mplcursors
from matplotlib.patches import Polygon
from typing import List, Dict, Any, Optional, Tuple, Union
from cartopy.io import shapereader
import geopandas as gpd
from cartopy.io import srtm
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
from matplotlib.colors import rgb_to_hsv, hsv_to_rgb, to_rgb
import matplotlib

from PipLine_V1.Classe_FER import FER




def assombrir_rgb(couleur:str,                           # Couleur d'entrée (nom de couleur Matplotlib ou triplet RGB).
                  facteur:Optional[float]=0.7       # Facteur multiplicatif appliqué à chaque composante (0.7 par défaut).
                  ) -> Tuple[float, float, float]:
    """
        Assombrit une couleur RGB d'un facteur donné.
    """

    r, v, b = to_rgb(couleur)

    return (r * facteur, v * facteur, b * facteur)


def fond_de_carte(
        ax: matplotlib.axes.Axes,
                  ):
    """
        Dessine le fond de carte de la France métropolitaine sur l'axe `ax`.

        Configure l'étendue géographique (0-10 °E, 45-55 °N), les côtes,
        les terres, les océans, les lacs et les rivières ; étiquette les
        fleuves définis dans `dico_fleuves`, puis trace chaque territoire
        de `dico_territoires` (intersecté avec les terres émergées pour
        ne garder que la partie continentale) et écrit son nom au centroïde.
    """

    from PipLine_V1.Constantes import dico_teritoires, dico_fleuves

    ax.set_extent([0, 10, 45, 55], crs=cartopy.crs.PlateCarree())
    ax.set_extent([0, 10, 45, 55], crs=cartopy.crs.PlateCarree())
    ax.add_feature(cartopy.feature.COASTLINE, zorder=1)
    ax.add_feature(cartopy.feature.LAND, facecolor="white", zorder=1)
    ax.add_feature(cartopy.feature.OCEAN, facecolor="lightblue", zorder=2)
    ax.add_feature(cartopy.feature.RIVERS, edgecolor="blue", linewidth=0.5, zorder=2)
    ax.add_feature(cartopy.feature.LAKES, facecolor="lightblue", edgecolor="black", linewidth=0.3, zorder=2)



    for nom, (lon, lat) in dico_fleuves.items():
        ax.text(
            lon, lat, nom,
            transform=cartopy.crs.PlateCarree(),
            fontsize=8,
            color="darkblue",
            style="italic",
            ha="left",
            va="center",
            zorder=3
        )

    terres = cfeature.NaturalEarthFeature("physical", "land", "50m")
    geom_terres = unary_union(list(terres.geometries()))
    print(dico_teritoires)
    i = 0
    for nom, points_poly in dico_teritoires.items():
        polygone_terrestre = ShapelyPolygon(points_poly).intersection(geom_terres)
        couleur = plt.get_cmap("Set3", len(dico_teritoires))(i)
        i += 1

        ax.add_geometries(
            [polygone_terrestre],
            crs=cartopy.crs.PlateCarree(),
            facecolor=couleur, alpha=0.4, edgecolor="darkred", linewidth=0, zorder=1,
        )

        ax.text(polygone_terrestre.centroid.x, polygone_terrestre.centroid.y, nom, fontweight="bold",
                transform=cartopy.crs.PlateCarree(),
                fontsize=10, ha="center", va="center", color=(assombrir_rgb(couleur, 0.5)), zorder=3)


def legende_carte(
        ax: matplotlib.axes.Axes,       # Axe cartographique auquel la légende est ajoutée.
        liste_context:List[str],        # Libellés des catégories à faire figurer dans la légende.
        color_map:str,                  # Nom de la carte de couleurs Matplotlib utilisée.
        alpha:float,               # Transparence appliquée aux marqueurs de la légende.
        titre: Optional[str]=None,
                  ) :
    """
            Construit la légende catégorielle d'une carte et l'ajoute à l'axe `ax`.

            Chaque catégorie de `liste_context` est représentée par un marqueur
            circulaire dont la couleur est issue de la carte de couleurs `color_map`,
            afin d'assurer la correspondance visuelle avec les points tracés sur la carte.
    """

    # --- Titres ---
    if titre is not None:
        ax.set_title(titre, fontsize=14, fontweight="bold")

    # --- Legende ---
    handles = [
        Line2D([0], [0],
               marker="o",  # marqueur circulaire
               linestyle="None",  # pas de ligne
               markerfacecolor=plt.get_cmap(color_map, len(liste_context))(i), alpha=alpha, markeredgecolor="black",
               linewidth=0.15, label=categorie)
        for i, categorie in enumerate(liste_context)
    ]

    ax.legend(
        handles=handles,
        title="Contexte",
        loc="upper left",  # position : upper left, lower right, etc.
        bbox_to_anchor=(1.02, 1),  # point situé juste à droite du coin haut droit de l'axe
        borderaxespad=0,
        framealpha=0.9,
    )


def plot_scatter_carte(fer:FER,                         # Objet FER contenant les tableaux `spatial` et `metha`.
                       col_sites:str,                   # Nom de la colonne de `metha` identifiant les sites.
                       titre:Optional[str]=None,
                       alpha:Optional[float]=1,    # Transparence des points (1 par défaut, opaque).
                       col_couleur:Optional[str]=None,  # Colonne catégorielle de `metha` utilisée pour colorer les points.
                       ax=None,                         # Axe cartographique existant sur lequel tracer.
                       **kwargs
                       ) -> None:
    """
        Trace une carte en nuage de points des sites archéologiques d'un objet FER.

        Chaque site est représenté par un point positionné selon ses coordonnées
        (easting, northing) ; la taille du point est proportionnelle au nombre
        d'objets recensés sur le site et sa couleur dépend, si `col_couleur`
        est renseigné, de la catégorie de cette colonne. Une légende et des
        annotations interactives (survol) complètent la carte.
    """

    df_spa = fer.spatial.copy()
    df_metha = fer.metha.copy()
    df_spa = df_spa[~df_metha[col_sites].duplicated()].reset_index(drop=True)
    df_metha = df_metha[~df_metha["classe"].duplicated()].reset_index(drop=True)
    col_nb_objets = df_metha.groupby(col_sites, dropna=False).size().rename("nb_objets")
    df_metha = df_metha[~df_metha[col_sites].duplicated()].reset_index(drop=True)
    df_metha = df_metha.merge(
        col_nb_objets,
        left_on=col_sites,
        right_index=True,
        how="left"
        )

    if col_couleur is None:
        color = 'steelblue'
        liste_info = ['commune', col_sites, "secteur", "datation", "nb_objets"]

    else:

        keys = pandas.MultiIndex.from_frame(df_metha[[col_couleur]])
        color = pandas.factorize(keys, sort=True)[0]
        liste_info = ['commune', col_sites, col_couleur, "secteur", "datation", "nb_objets"]

    if ax is None:
        fig = plt.figure(figsize=(10, 10))
        ax = fig.add_subplot(1, 1, 1, projection=cartopy.crs.PlateCarree())
        is_standalone = True

    else:
        fig = ax.figure
        is_standalone = False

    fond_de_carte(ax)
    liste_taille = [max(nb * 10, 30) for nb in list(df_metha["nb_objets"])]
    liste_context = ["Agglomeration", "Atelier métallurgique", "Habitat rurale", "Habitat élitaire", "NON DEFINIT"]
    color_map = "Dark2"
    legende_carte(ax=ax,
                  liste_context=liste_context,
                  color_map=color_map,
                  alpha=alpha,
                  titre=titre,)

    scatter = ax.scatter(
        df_spa["easting"], df_spa["northing"],
        s= liste_taille,
        c=color,
        cmap=color_map,
        alpha=alpha,
        edgecolor="black",
        linewidth=0.25,
        zorder=10,
        **kwargs,
    )

    cursor = mplcursors.cursor(scatter, hover=mplcursors.HoverMode.Transient)
    @cursor.connect("add")
    def on_add(sel):
        """
                Callback appelé à chaque sélection (survol d'un point) :
                construit et affiche l'annotation textuelle listant les
                informations du site correspondant (commune, secteur, datation, etc.).
        """

        if liste_info is not None:
            index = sel.index
            lignes = []
            for info in liste_info:
                lignes += [f"{info} : {df_metha.loc[index][info]}"]
                texte = "\n".join(lignes)
            sel.annotation.set_text(texte)
            sel.annotation.get_bbox_patch().set(fc=plt.get_cmap('tab10', 4)(0), alpha=0.8)

    if is_standalone:
        plt.show()

    return ax