# Margot à La Réunion

Carte 3D réelle de La Réunion (relief, satellite, bâtiments, vraies routes) avec les sorties classées par effort pour la cheville, l'agenda des fêtes jusqu'en mars 2027 et le réglage soleil/météo.

En ligne : https://v2b-studio.github.io/margot-reunion/

Tout tient dans `index.html` : données des lieux (`const S`), agenda (`const E`), style et code. Modifier, pousser, le site se met à jour en une minute.

## Saison Réunion 2027 (application des week-ends)

En ligne : https://v2b-studio.github.io/margot-reunion/saison/ (installable sur le téléphone : Safari, Partager, « Sur l'écran d'accueil »).

Mise à jour : l'Excel « Saison Réunion 2027 » reste la référence. `python3 saison/outils/excel_vers_donnees.py Saison.xlsx` régénère `saison/donnees.js`, puis on pousse. Penser à reporter la nouvelle version dans `saison/sw.js` (constante VERSION) pour que les téléphones rechargent.

## Kiosques de La Réunion (inventaire photo)

En ligne : https://v2b-studio.github.io/margot-reunion/kiosques/ (installable : Safari, Partager, « Sur l'écran d'accueil » ; Android : Chrome, menu, « Installer l'application »).

Carte Plan / Satellite / 3D des 380 sites (environ 725 kiosques), fiches mémo, photos de repérage, export texte, PDF et CSV, bouton « Ma position ». Les fiches et photos restent sur le téléphone (exporter le CSV pour archiver). Satellite embarqué à 2 m (`t15`, `t16`), puis IGN en direct jusqu'au niveau 19 au zoom fort ; tout ce qui a été vu reste disponible hors réseau.

Mise à jour : l'artefact claude.ai reste la source. `pwa.py` (hors dépôt) régénère ce dossier ; changer `VERSION` dans `kiosques/sw.js` pour que les téléphones rechargent.
