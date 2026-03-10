import math
import autograd.numpy as np
#outputNames = {'rho0','rhoa', 'PMatBob','DensBob','Pertes_fer_Kg','mur','PMatCM','DensCM'})
def	materiaux(bobinage, circuit_mag, bt):
    #Bobinage: 'paramètre discret du bobinage : 0 (Cu) / 1 (Al)' = 0,
    #circuit_mag: 'paramètre discret du circuit magnétique : 0 (M6) / 1 (M2)' = 0):
    # bt : induction magnétique (T)

    ret=np.empty(8)
    #Bobinage (cuivre ou aluminium)
    # 0:cuivre
    if (bobinage==0):
        rho0 = 1.6e-8	#rho=rho0*(1+rhoa*(T-20))
        rhoa = 0.0043	#rho0=1.6e-8 ohm.m, rhoa=0.0043 1/°K
        PMatBob = 5			#PMatBob=5€/kg
        DensBob = 8900		#DensBob=8900 kg/m3
    # 1:aluminium
    else:
        rho0 = 2.4e-8	#rho=rho0*(1+rhoa*(T-20))
        rhoa = 0.0039	#rho0=2.4e-8 ohm/m, rhoa=0.0039 1/°K
        PMatBob = 2.5		#PMatBob=2.5€/kg
        DensBob = 2700		#DensBob=2700 kg/m3

    #Circuit magnétique (tôle laminée aliage de silicium à grain orientés), M6 ou M2
    # 0: tole M6, 0.35mm
    if (circuit_mag==0):
        pertes = -4.8306908+11.9188158*bt -9.2613063*bt**2 +2.60138222*bt**3
        mur = 8000	#mur=8000
        PMatCM = 2		#PMatCM=2€/kg
        DensCM = 7650	#DensCM=7650 kg/m3
    # 1: tole M2, 0.18mm
    else:
        pertes = -5.94501+14.63921*bt -11.63102*bt**2 +3.19529*bt**3

        mur = 15000	#mur=15000
        PMatCM = 3		#PMatCM=3€/kg
        DensCM = 7650	#DensCM=7650 kg/m3

    dico = {'rho0': rho0, 'rhoa': rhoa, 'PMatBob': PMatBob, 'DensBob': DensBob, 'Pertes_fer_Kg':pertes,
            'mur': mur, 'PMatCM': PMatCM, 'DensCM': DensCM}

    return dico
