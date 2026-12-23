# SURGE — System Design & Économie (Modèle : gpt-5.6-terra)

SURGE est un puzzle arcade 6×8 : boucle en 8 directions, ray-cast epsilon, puis gravité et poussée par le bas.  
SEC-01 couvre 0–799 : 3 couleurs, aucune entrave, aucun auto-bonus.  
SEC-02 couvre 800–1999 : verrous 2 crans, Surcharge 5→0, auto-bonus et CLEAN accessibles.  
La 4e couleur violette entre à 1500 score et reste active ensuite.  
SEC-03 couvre 2000–3499 : Rush Tempo régulier, bords rouges striés, poussée accélérée 4 s.  
SEC-04 couvre 3500–4999 : Rush + Tassement forcé + tuiles Gel.  
SEC-05+ démarre à 5000 : vagues de deux poussées, Rush, Tassement et Gel plus fréquents.  
Un verrou intact vaut 2 crans bleus ; un verrou fissuré vaut 1 cran orange ; 0 cran libère la tuile.  
Chaque Vortex retire 1 cran et crédite aussi la jauge FREIN.  
PURGE charge 1 segment par combo : 3 combos donnent 1 charge, maximum 3.  
PURGE consomme 1 charge, supprime une couleur choisie et vaut 80 points par tuile retirée.  
FREIN charge 1 segment par Vortex : 2 Vortex donnent 1 charge, maximum 3.  
FREIN consomme 1 charge, ralentit les poussées pendant 5 s.  
CLEAN reste verrouillé en SEC-01 ; dès SEC-02, 4 crans détruits donnent 1 charge, maximum 2.  
CLEAN consomme 1 charge, enlève 1 cran à tous les verrous et vaut 50 points par cran.  
Chaque gain de segment vole visuellement vers la carte du dock concernée.  
Les auto-bonus existent sur une seule tuile maximum : ×2, ⚡ ou 💥.  
×2 double le score 6 s ; ⚡ ajoute 35 SURGE et évite la pénalité ; 💥 nettoie un anneau sans casser un verrou intact.  
SURGE gagne 22 par boucle complète ; à 100, la poussée pause 3,5 s puis subit une pénalité temporaire.  
La respiration ajoute du délai après Vortex, changement de secteur et fin de SURGE.  
Tout changement de secteur et tout malus annonce sa cause par bandeau brutaliste et légère secousse.
