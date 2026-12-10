
#col_Mag =  ['na', 'mg', 'al', 'si', 'p', 's', 'cl', 'k', 'ca', 'ti', 'mn', 'fe']
col_Mag =  ['na', 'mg', 'al', 'si', 'p', 's', 'k', 'ca', 'ti', 'mn', 'fe'] # On a enlevé 'cl' car absent des données d'Alexandre, ne pas oublier de le rajouter au besoin


col_Min_Tra = ['sc', 'v', 'cr', 'co', 'ni', 'cu', 'zn', 'ga', 'ge', 'as',
               'rb', 'sr', 'y', 'zr', 'nb', 'mo', 'pd', 'cd',
               'in', 'sn', 'sb', 'cs', 'ba', 'la', 'ce', 'pr', 'nd', 'sm',
               'eu', 'gd', 'tb', 'dy', 'ho', 'er', 'tm', 'yb', 'lu', 'hf', 'ta',
               'w', 'pb', 'bi', 'th', 'u']
# On a enlevé ['c', 'se', 'ru', 'ag', 'te', 'tl'] car absent des données d'Alexandre, ne pas oublier de le rajouter au besoin

col_Min_Tra_select = ["ce", "eu", "hf", "la", "nb", "nd", "sm", "u", "y", "yb", "th"]

col_Min_Tra_autre = ['c', 'sc', 'v', 'cr', 'co', 'ni', 'cu', 'zn',
                       'ga', 'ge', 'as', 'se', 'rb', 'sr', 'zr', 'mo', 'ru', 'pd',
                       'ag', 'cd', 'in', 'sn', 'sb', 'te', 'cs', 'ba', 'pr',
                       'gd', 'tb', 'dy', 'ho', 'er', 'tm', 'lu', 'ta',
                       'w', 'tl', 'pb', 'bi',]


p1 = (-1.44, 48.7, )
p2 = (-2.74, 47.62, )
p3 = (1.55, 50.27, )
p4 = (4.66, 49.94, )
p5 = (5.59, 48.19, )
p6 = (3.11, 46.98, )
p7 = (3.26, 51.35, )
p8 = (4.35, 51.27, )
p9 = (6.72, 52.73, )
p10 = (8.51, 53.39, )
p11 = (7.93, 50.76, )
p12 = (11.21, 53.15, )
p13 = (8.86, 54.26, )
p14 = (-1.58, 43.45, )
p15 = (3.17, 42.45, )
p16 = (4.36, 43.49, )
p17 = (4.79, 43.91, )
p18 = (6.65, 44.9, )
p19 = (7.39, 43.74, )
p20 = ( 7.61,47.22, )
p21 = (8.27, 49.5, )
p22 = (10.12, 49.5, )
p23 = (9.92, 47.38, )

p10_bis = (7.85, 54.55)
p7_bis = (1.97, 52.36)
p3_bis = (0.95, 50.05)
p1_bis = (-2.35, 49.87)
p16_bis = (4.53, 42.49)
p19_bis = (7.6, 42.49)




GPS_Neustrie = [[p1_bis, p1, p2, p6, p5, p4, p3, p3_bis], "Neustrie"]
GPS_Aquitaine = [[p2, p6, p17, p16, p15, p14], "Aquitaine"]
GPS_Austrasie = [[p3_bis, p3, p4, p5, p20, p21, p22, p12, p11, p9, p8, p7, p7_bis], "Austrasie"]
GPS_Bourgogne = [[p5, p6, p17, p18, p20], "Bourgogne"]
GPS_Provence = [[p16_bis, p16, p17, p18, p19, p19_bis], "Provence"]
GPS_Frise = [[p7_bis, p7, p8, p9, p10, p10_bis], "Frise"]
GPS_Saxe = [[p10, p9, p11, p12, p13, p10_bis], "Saxe"]
GPS_Souabe = [[p20, p21, p22, p23], "Souabe"]
GPS_Royaume_Lombard = [[],"Royaume Lombard"]

dico_fleuves = {
        "Seine": (3.57, 48.72),
        "Loire": (2, 47.62),
        # "Garonne": (-0.60, 44.80),
        "Moselle": (6.75, 49.65),
        "Marne": (4,49.15),
        "Yonne": (3,47.85),
        "Rhône": (4.85, 45.20),
        "Rhin": (8.4, 49.00),
        # "Danube": (16.50, 48.30),
        "Meuse": (5.00, 49.80),
        # "Elbe": (10.50, 51.50),
        "Pô": (9.50, 45.5),
    }

dico_teritoires = {
        "Neustrie": [p1_bis, p1, p2, p6, p5, p4, p3, p3_bis],
        "Aquitaine": [p2, p6, p17, p16, p15, p14],
        "Austrasie": [p3_bis, p3, p4, p5, p20, p21, p22, p12, p11, p9, p8, p7, p7_bis],
        "Bourgogne": [p5, p6, p17, p18, p20],
        "Provence": [p16_bis, p16, p17, p18, p19, p19_bis],
        "Frise": [p7_bis, p7, p8, p9, p10, p10_bis],
        "Saxe": [p10, p9, p11, p12, p13, p10_bis],
        "Souabe": [p20, p21, p22, p23],
        }
