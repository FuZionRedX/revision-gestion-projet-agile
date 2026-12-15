# Génération des vidéos

Python + cairo (dessin) + ffmpeg (encodage) + Piper (voix off).

- `pip install cairocffi piper-tts numpy`
- La voix française `fr-siwis-medium` (licence CC-BY 4.0, jeu de données SIWIS) se place dans `voix/` :
  https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-fr-siwis-medium.tar.gz
- `python3 v1_pert.py` génère `out/pert.mp4` ; `python3 v1_pert.py 30 60` produit seulement des images de contrôle.
