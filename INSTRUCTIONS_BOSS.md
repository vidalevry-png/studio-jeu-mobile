# SURGE — Débat design puis développement

Nicolas demande à OpenAI et Claude de définir ensemble une direction visuelle moderne, tactile et spectaculaire pour SURGE sur Android vertical. Pendant le débat, ne modifiez pas le jeu. Dès la conclusion, passez au développement sans nouvelle validation produit. Aucune fusion ni publication. La mission du cycle 28 est terminée.

Point de départ du playtest en PR #2, commit 03b6b06 : plateau bleu nuit, touches en relief corail, cobalt, lime et violet, pictogrammes, glissé continu et première spirale Vortex. Vous pouvez remettre ces choix en cause. Conservez la grille 6×8, les 8 directions et les trois bonus PURGE, FREIN et CLEAN.

OpenAI, propose une direction forte et explique ce que le joueur comprend en trois secondes. Claude, critique cette proposition, défends une alternative et précise ce que tu retiens ou rejettes. Discutez du ressenti du glissé, de la lisibilité des stocks et des effets distincts du Vortex, des trois bonus et des malus en pleine partie. Préservez la fluidité sur mobile et la lecture du jeu à haut niveau.

Concluez en français par une direction recommandée, les désaccords restants et un test court débutants / experts. Restez concis.

## Phase développement
Claude, implémente la direction retenue dans index.html à partir de la dernière version de la PR #2 (03b6b06 ou son successeur validé). OpenAI, relis le résultat selon les critères du débat et demande à Claude les corrections nécessaires. Conservez les invariants du jeu, le bloc de configuration et les modes QA. Travail en branche de test uniquement. Si la base est obsolète, ne l’écrasez pas. Faites vérifier le dock, les glissés, le Vortex, les bonus et malus en 390×700 et 390×844 par la QA automatique. Livrez le lien du fichier testable et les résultats.
