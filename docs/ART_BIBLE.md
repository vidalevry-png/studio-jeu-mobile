# SURGE — Art Bible v2.0 ("Street-Pop / Cel-Shading")

## Direction artistique globale
- Jeu de puzzle mobile arcade vertical **ultra-nerveux** (390×844), esthétique **Street-Pop / Cel-Shading** inspirée *comic / graffiti / stickers urbains* (pensez *Persona 5 × Splatoon × Jet Set Radio*).
- **Objectif :** stop-scroll instantané en 2 secondes dans un feed TikTok, zéro look "dashboard de dev" ou formes géométriques plates (△ □ ◇ ○ définitivement abandonnés).
- **Trait & Matière :** contours en **encre noire épaisse et nette (`#0D0D12`, 3–4 px équivalent à 48 px)**, aplats de couleurs saturées + **ombres dures cel-shaded à 2 tons** (zéro dégradé mou), reflets spéculaires blancs tranchés en virgule/lame, micro-accent de trame *halftone* très léger autorisé.
- **Éclairage unique :** source venant du **haut-gauche (45°)** sur tous les assets.
- **Fond du plateau :** ardoise-acier sombre `#101522` → `#171F33` avec trame halftone discrète. Les silhouettes blanches/lumineuses internes et couleurs vives doivent éclater à **48 px**.

## Les 4 pièces iconiques officielles (anti-daltoniens par silhouette unique)
- `C1` (`tile_c1`) — **Crâne en flammes** corail/orange (`#FF4F38` / `#FF8826`, crâne espiègle/féroce blanc crème encastré dans des flammes cel-shaded)
- `C2` (`tile_c2`) — **Éclair électrique** bleu (`#2B7FFF` / `#00E0FF`, éclair comic épais en zigzag avec slash spéculaire blanc)
- `C3` (`tile_c3`) — **Étoile narquoise** lime (`#B8FF2E`, étoile 5 branches avec visage cartoon malicieux/énervé souriant)
- `C4` (`tile_c4`) — **Couronne-œil** violette (`#A855F7` / `#C026D3`, couronne dégoulinante royale avec œil stylisé au centre)

## Overlays, bonus et icônes du dock (même famille encre noire + cel-shading)
- **Verrou intact (`overlay_lock_intact`) :** cage acier riveté + cadenas **avec 2 pastilles LED bleues allumées** (centre transparent ajouré !).
- **Verrou fissuré (`overlay_lock_fissured`) :** cage acier fracturée + **brèches orange incandescent `#FF9900` + 1 seule pastille LED allumée** (centre transparent !).
- **Gel (`overlay_freeze`) :** éclats de glace comic cyan `#5CE1E6` translucide (silhouette très distincte du métal).
- **Surcharge (`node_overcharge`) :** cadre hazard diagonales rouge `#FF1744` / jaune `#FFD600` (centre ouvert pour le chiffre `5→0`).
- **PANIC NODE (`node_panic`) :** étoile/bombe supernova or liquide `#FFD600` ultra-expressive.
- **Auto-bonus :** `×2` sticker blanc/or, `⚡` batterie/éclair cyan `#00F0FF`, `💥` onde de choc magenta `#FF2DAA`.
- **Dock (3 stickers inclinables en code) :**
  - `PURGE` : **crâne en flammes** corail/rouge
  - `FREIN` : **chronomètre / bouton pause givré** cyan `#00E0FF` *(PAS d'aimant en U — doit évoquer le ralentissement)*
  - `CLEAN` : **bombe de peinture graffiti** lime `#B8FF2E`

## Interdits stricts
- Aucune forme géométrique plate (triangle/carré/losange simple), aucun look "jeu Flash" ou néon flou.
- Aucune ombre portée externe débordant du canvas de l'asset.
- Aucun gore réaliste (rester stylisé arcade / cartoon street-pop compatible PEGI 7/12).
- Aucun texte généré sauf `×2` / `x2` sur `bonus_double` (le code dessine `CRACK!`, `COMBO ×5!`, `SURTENSION!`, `TAP ×N`).
- Centre obligatoirement transparent sur tous les assets `kind: "overlay"` pour laisser lire la pièce dessous.
