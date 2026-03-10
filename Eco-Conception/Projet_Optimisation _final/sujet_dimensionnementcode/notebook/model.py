    #!/usr/bin/env python

'''model.py: Modele de dimensionnement d'un transformateur triphase 3 colonnes.'''
__author__ = "B.Delinchant / G2ELab"


# Using AUTOGRAD : Don't use
#     Assignment to arrays A[0,0] = x
#     Implicit casting of lists to arrays A = np.sum([x, y]), use A = np.sum(np.array([x, y])) instead.
#     A.dot(B) notation (use np.dot(A, B) instead)
#     In-place operations (such as a += b, use a = a + b instead)
#     Some isinstance checks, like isinstance(x, np.ndarray) or isinstance(x, tuple), without first doing from autograd.builtins import isinstance, tuple.


from materiaux import *

def transfo(bt : 'induction magnétique (T)',
            dI : 'densité de courant (A/mm²)',
            h  : 'hauteur des bobinages (m)',
            N2 : 'nombre de spires au secondaire',
            mat_bob : 'paramètre discret du bobinage : 0 (Cu) / 1 (Al)' = 0,
            mat_CM  : 'paramètre discret du circuit magnétique : 0 (M6) / 1 (M2)' = 0):

    #Definition des constantes
    mu0 = 4*math.pi*1e-7    #m.kg.s-2.A-2, permeabilité du vide

    #Definition des paramètres fixes :
    charge=20       # en %, Taux moyen annuel de charge du transformateur
    duree=10        # nombre d'année d'utilisation du transfo
    prix_elec=0.1   # euro/(kW.h) 10 centimes d'euro du kW.h
    taux=5          # Taux d'intérêt (en %)
    densIso=1094    # kg/m^3, densité massique de l'isolant
    f=50            # Hz, fréquence
    F1=0.6          # facteur de remplissage du bobinage haute tension
    F2=0.7          # facteur de remplissage du bobinage basse tension
    FI=0.8          # facteur de foisonnement des tôles lié aux gradins
    S=250000        # V.A, puissance apparente
    T=120           # °C, Température de fonctionnement des bobinages
    U1=20000        # V, tension primaire
    U2=410          # V, tension secondaire

    #Calcul des grandeurs electrique par enroulement pour un couplage Dyn
    sqrt3 = math.sqrt(3)
    I1 = S / (sqrt3 * U1)  # A
    J1 = I1 / sqrt3  # A
    I2 = S / (sqrt3 * U2)  # A
    V2 = U2 / sqrt3  # V
    k = V2 / U1  # coefficient de transformation
    N1 = N2 / k  # nombre de tours au primaire

    # Calcul des distances d'isolement
    Eclac = 3.1e6  # V/m
    UchocBT = 40e3  # V
    UchocHT = 145e3  # V
    D1 = UchocBT / Eclac  # m
    D2 = UchocHT / Eclac  # m
    D6 = D2  # m
    D7 = D2  # m
    D5 = D2 / 2.0  # m
    D3 = D1  # m
    D4 = D1  # m

    # section de fer (m²)
    Sfer = math.sqrt(2.0) * U1 / (2 * math.pi * f * bt * N1)
    # Largeur d'une colonne du transformateur (m)
    ld = 2 * np.sqrt(Sfer / (FI * math.pi))
    # hauteur du transfo (m)
    hauteur = h + 2 * ld  # hauteur totale
    Hht = h - D6 - D7  # hauteur enrouelement BT
    Hbt = h - D3 - D4  # hauteur enrouelement HT
    # Calcul de la largeur des bobines primaires et secondaires
    # à partir de la densité de courant admissible
    g = (N1 * J1) / (Hht * F2 * dI * 1e6)
    A = (N2 * I2) / (Hbt * F1 * dI * 1e6)
    # Calcul du diametre moyen des bobines
    DmBT = ld + 2.0 * D1 + A
    DM = DmBT + A + D2
    DmHT = DM + D2 + g

    #chargement des données de la base de matériaux
    mat=materiaux(mat_bob, mat_CM, bt)
    # CALCUL DE R2
    # resistivity of windings
    rho=mat['rho0']*(1+mat['rhoa']*(T-20))    # unit rho="Ohm.m"

    l1=math.pi*DmHT*N1  # unit l1="m"
    S1=g*Hht*F2/N1      # unit S1 ="m^2"
    rHT=rho*l1/S1       # unit rHT="ohm"
    l2=math.pi*DmBT*N2  # unit l2="m"
    S2=A*Hbt*F1/N2      # unit S2 ="m^2"
    rBT=rho*l2/S2       # unit R2 ="ohm"

    R2 = rBT + k*k*rHT  # unit rBT="ohm"
    R2pu=R2*I2/V2*100   # unit R2pu="-" label R2pu="Resistance totale ramenée au secondaire (par unité)"

    # Calcul des pertes Joules totales
    # Pj = 3*R2*I2*I2*cosphi
    Pj = 3*R2*I2*I2     # unit Pj ="W"

    # Calcul de l'inductance de fuite
    L2 = mu0 *math.pi*N2*N2*((A*DmBT+g*DmHT)/3+D2*DM)/h    # unit L2="H"
    X2 = L2*2*math.pi*f # unit X2="ohm"
    X2pu=X2*I2/V2*100   # unit X2pu="-"

    # Calcul de la tension de court-circuit
    Z2=np.sqrt(X2**2+R2**2)    # unit Z2="ohm"
    U1CCpu=Z2*I2/(k*U1)*100    # unit U1CCpu="%"

    # Calcul de la reluctance équivalente
    Rjambe=h/(mu0*mat['mur']*Sfer)    # unit Rjambe="H-1"
    Rculasse=(1.5*ld+2*(D1+g+D2+A+D3))/(mu0*mat['mur']*Sfer)    # unit Rculasse="H-1"
    Rtemp=2*Rculasse+Rjambe    # unit Rtemp="H-1"
    Req=Rjambe+Rtemp*Rculasse/(Rculasse+Rtemp)+2*Rculasse    # unit Req="H-1"

    # Calcul de la longueur totale du transformateur
    ltt = 6*(ld/2.0 + D1 + g + D2 + A + D5)    # unit ltt="m"

    # Calcul du volume de fer
    Vol_fer = Sfer *(8.0*(D1 + A + D2 + g + D5) + 6.0*ld + 3.0*h)    # unit Vol_fer = "m^3"

    # Calcul de la masse de fer
    Masse_fer = mat['DensCM']*Vol_fer    # unit Masse_fer = "kg" label Masse_fer="masse du circuit magnetique"

    # Calcul du volume du cuivre
    Vol_bob = 3.0*math.pi*(Hbt*A*F1*DmBT + Hht*g*F2*DmHT)    # unit Vol_bob = "m^3"

    # Calcul de la masse des enroulements
    Masse_bob = mat['DensBob']*Vol_bob    # unit Masse_bob="kg" label Masse_bob="masse du bobinage"

    # Calcul du volume de dielectrique
    Vol_isolant = 3.0*math.pi*(Hbt*A*(1-F1)*DmBT + Hht*g*(1-F2)*DmHT)    # unit Vol_isolant = "m^3"

    # Calcul du masse de dielectrique
    Masse_isolant = densIso*Vol_isolant    # unit Masse_isolant = "kg"

    # Calcul de la réactance magnétisante
    Xmu=2*math.pi*f*N1*N1/Req    # unit Xmu="ohm"

    # Calcul des pertes fer au Kilo: interpolation par les moindres carres
    # unit Pertes_fer_Kg ="W/kg"

     # Calcul des pertes fer totales
    Pfer = mat['Pertes_fer_Kg']*Masse_fer    # unit Pfer="W"
    Rmu=3*U1*U1/Pfer    # unit Rmu="ohm"

    # Calcul du courant à vide
    Zmu=Xmu*Rmu/np.sqrt(Xmu*Xmu+Rmu*Rmu)    # unit Zmu="ohm"
    J10=U1/Zmu    # unit J10="A" label J10="courant à vide d'un enroulement"
    I10pu=sqrt3*J10/I1*100    # unit I10pu="%"

    # Chute de tension
    # sinphi=np.sqrt(1-cosphi*cosphi)
    # dU_pu=R2pu*cosphi+X2pu*sinphi+pow( -R2pu*sinphi+X2pu*cosphi, 2.0)/100
    dU_pu=R2pu+pow( X2pu, 2.0)/100    # unit dU_pu = "-" label dU_pu="Chute de tension (par unité)"

    # rendement
    rendement=(S-Pfer-Pj)/S*100    # unit rendement = "%"

    #####################
    # Modèle économique #
    #####################

    # Calcul du cout des enroulements (cuivre ou alu)
    Prix_bob = mat['PMatBob']*Masse_bob    # unit Prix_bob = "euro"
    # Calcul du cout du fer
    Prix_fer = mat['PMatCM']*Masse_fer    # unit Prix_fer = "euro"
    # Cout matière
    Prix_Matieres = Prix_fer + Prix_bob    # unit Prix_matieres = "euro"

    # Valeur actualise du cout des pertes pendant 10 ans avec i=5% d'interets et
    # 8760 heures et un prix de l'energie de 0.10 euro/(kW.h)

    pertes_annuelles_fer = Pfer*1e-3*8760           # unit pertes_annuelles_fer="kW.h"
    pertes_annuelles_bob = Pj*1e-3*8760*charge/100  # unit pertes_annuelles_bob="kW.h"
    pertes_annuelles_totales = pertes_annuelles_fer + pertes_annuelles_bob    # unit pertes_annuelles_totales="kW.h"
    pertes_totales = pertes_annuelles_totales*duree # unit pertes_annuelles_totales="kW.h"

    # Calcul des pertes capitalisees
    actualisation=(pow(1+taux/100, duree)-1)/(pow(1+taux/100, duree)*taux/100)
    Prix_Pertes_fer = prix_elec*actualisation*pertes_annuelles_fer    # unit Prix_Pertes_fer = "euro"
    Prix_Pertes_joules = prix_elec*actualisation*pertes_annuelles_bob    # unit Prix_Pertes_joules = "euro"

    # Cout de l'utilisation
    Prix_Pertes = Prix_Pertes_joules + Prix_Pertes_fer    # unit Prix_Pertes = "euro"

    # Calcul du prix total du transformateur
    Prix_total = Prix_Pertes + Prix_Matieres    # unit Prix_total = "euro"

    #RETOUR : doit être locals().items()
    return locals().items()