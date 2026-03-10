import autograd.numpy as np



# Base de données d'analyse de cycle de vie
# Origine : Bilan produit
# Source : Ecoinvent 2.0
# 
# NOMENCLATURE
# 
# indexes des tableaux:
# 
# 0: Consommation énergie NR
# 1: Consommation ressources
# 2: Effet de serre GWP 100 mod
# 3: Acidification
# 4: Eutrophisation (air eau sol)
# 5: Pollution photochimique
# 6: Ecotoxicité aquatique
# 7: Toxicité humaine
# 
# 
# Matériaux et Process: phase de production
# à multipliser par la masse en kg
# //Cu
# M1: Cuivre (recyclé)
# P1a: Fabrication moyenne en cuivre
# P1b: Filage de cuivre
# //Al
# M2: Aluminium mix européen
# P2a: Fabrication moyenne en aluminium
# P2b: Laminage de feuille aluminium
# //M6 :
# M5: Acier courant faiblement allié
# 2h : P5: Usinage laser CO2 4KW (à multiplier par le nombre d'heures et non pas la masse)
# //M2 :
# M4: Acier neuf faiblement allié
# 4h : P5: Usinage laser CO2 4KW (à multiplier par le nombre d'heures et non pas la masse)
# 
# //Générique
# M3: Epoxide (résine)
# P3: Injection
# P4: Laminage de feuilles acier 
# 

import autograd.numpy as np

M1 = np.array([ 2.65E+01, 1.25E-02, 1.79E+00, 2.14E-02, 1.37E-02, 8.82E-04, 3.48E+00, 8.55E+00])
P1a = np.array([ 3.05E+01, 1.28E-02, 1.83E+00, 3.66E-02, 4.05E-02, 1.40E-03, 1.05E+01, 3.36E+01])
P1b = np.array([ 8.77E+00, 3.61E-03, 4.80E-01, 7.00E-03, 7.40E-03, 2.73E-04, 1.89E+00, 5.92E+00])
M3 = np.array([ 1.33E+02, 5.94E-02, 6.67E+00, 4.04E-02, 6.35E-03, 1.17E-03, 2.46E-01, 5.24E-01])
P3 = np.array([ 2.69E+01, 1.09E-02, 1.33E+00, 5.00E-03, 2.88E-03, 2.46E-04, 4.73E-01, 6.91E-01])
M4 = np.array([ 2.91E+01, 1.73E-02, 2.08E+00, 8.27E-03, 4.77E-03, 1.18E-03, 2.37E+00, 1.08E+01])
P4 = np.array([ 6.22E+00, 2.97E-03, 3.59E-01, 1.36E-03, 7.56E-04, 1.28E-04, 3.93E-01, 1.70E-01])
P5 = np.array([ 7.94E+02, 2.92E-01, 3.96E+01, 1.94E-01, 1.40E-01, 7.85E-03, 2.49E+01, 3.56E+01])

M2 = np.array([ 1.13E+02, 4.93E-02, 8.34E+00, 3.95E-02, 1.42E-02, 3.29E-03, 5.74E+00, 4.06E+01])
P2a = np.array([ 4.96E+01, 2.08E-02, 3.29E+00, 1.39E-02, 6.29E-03, 9.64E-04, 2.03E+00, 9.90E+00])
P2b = np.array([ 1.08E+01, 4.41E-03, 5.99E-01, 2.23E-03, 1.26E-03, 1.26E-04, 2.74E-01, 8.91E-01])
M5 = np.array([ 2.64E+01, 1.46E-02, 1.75E+00, 6.74E-03, 3.93E-03, 8.80E-04, 2.07E+00, 7.22E+00])


# Transport: Train de fret européen,
# à multipliser par la distance en km et le poids total en tonnes

trans = np.array([ 7.12E-01, 2.78E-04, 3.95E-02, 2.13E-04, 1.05E-04, 8.92E-06, 1.66E-02, 2.63E-02])


# Utilisation :
# à multipliser par la consommation en kWh
# NRJ_fr: Electricité moyenne tension France
# NRJ_eu: Electricité moyenne tension Europe


NRJ_fr = np.array([ 1.18E+01, 6.27E-04, 9.43E-02, 5.38E-04, 1.82E-04, 2.04E-05, 4.24E-02, 1.36E-01])
NRJ_eu = np.array([ 10.08940245, 0.0036969, 0.50033, 0.0022302, 1.45E-03, 8.87E-05, 2.37E-01, 2.46E-01])

# Fin de vie des matériaux:
# à multipliser par la masse en kg

M1_fdv = np.array([ 6.44E-01, 2.75E-04, 3.42E-02, 1.46E-04, 2.87E-05, 4.95E-06, 1.59E-03, 7.25E-03])
M3_fdv = np.array([ -9.41E+00, -2.15E-03, 9.75E-01, 3.12E-04, 2.09E-04, -1.06E-05, 3.47E-03, -1.17E-02])
M4_fdv = np.array([ -7.94E+00, -4.52E-03, -5.26E-01, -1.80E-03, -3.49E-04, -3.04E-04, -2.34E-01, -1.78E-01])
M2_fdv = np.array([ -3.55E+01, -1.56E-02, -2.56E+00, -1.26E-02, -1.00E-03, -5.11E-04, -1.26E+00, -1.19E+01])
M5_fdv = np.array([ -4.79E+00, -2.75E-03, -3.19E-01, -1.08E-03, -2.09E-04, -1.89E-04, -1.47E-01, -1.10E-01])

def prod(type_bob, masse_bob, type_cm, masse_cm, masse_resine):
		nb=8
		#double prod[]=new double[8]
		# Cu
		# M1: Cuivre (recyclé)
		# P1a: Fabrication moyenne en cuivre
		# P1b: Filage de cuivre*/
		prod=np.empty(nb)
		if (type_bob==0):
			prod=masse_bob*(M1+P1a+P1b)
		# Al
		# M2: Aluminium mix européen
		# P2a: Fabrication moyenne en aluminium
		# P2b: Laminage de feuille aluminium*/
		else:
			prod=masse_bob*(M2+P2a+P2b)
		# M6 :
		# M5: Acier courant faiblement allié
		# P5: Usinage laser CO2 4KW */
		if (type_cm==0):	#M6
			prod=prod+masse_cm*M5+2*P5 #2h de découpe laser pour M6
		# M2 :
		# M4: Acier neuf faiblement allié
		# P5: Usinage laser CO2 4KW */
		else :
			prod=prod+masse_cm*M4+4*P5 #4h de découpe laser pour M2
		# pour tout le monde :
		# M3: Epoxide (résine)
		# P3: Injection
		# P4: Laminage de feuilles acier */
		prod=prod+masse_cm*P4+masse_resine*(M3+P3)
		
		return prod


#
def util(conso):
	return conso*NRJ_eu

def transport(masse_bob, masse_cm, masse_resine):
    return trans * (masse_bob + masse_cm + masse_resine) / 1000 * 2000 # 2000km

#
# @StaticFacet(museModel = "fin", outputSize = 8, outputNames = {"indicators"})
# @Compute
def fin(type_bob, masse_bob, type_cm, masse_cm, masse_resine):
	# M1: Cuivre (recyclé)
	if (type_bob==0):
		ret=masse_bob*M1_fdv
	# M2: Aluminium mix européen
	else:
		ret=masse_bob*M2_fdv
	# M5: Acier courant faiblement allié
	if (type_cm==0):	#M6
		ret=ret+masse_cm*M5_fdv
	#M4: Acier neuf faiblement allié
	else:
		ret=ret+masse_cm*M4_fdv
	# M3: Epoxide (résine)
	ret=ret+masse_resine*M3_fdv
	return ret

