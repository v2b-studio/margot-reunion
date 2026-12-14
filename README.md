# Margot à La Réunion

Carte 3D réelle de La Réunion (relief, satellite, bâtiments, vraies routes) avec les sorties classées par effort pour la cheville, l'agenda des fêtes jusqu'en mars 2027 et le réglage soleil/météo.

En ligne : https://v2b-studio.github.io/margot-reunion/

Tout tient dans `index.html` : données des lieux (`const S`), agenda (`const E`), style et code. Modifier, pousser, le site se met à jour en une minute.

## Saison Réunion 2027 (application des week-ends)

En ligne : https://v2b-studio.github.io/margot-reunion/saison/ (installable sur le téléphone : Safari, Partager, « Sur l'écran d'accueil »).

Mise à jour : l'Excel « Saison Réunion 2027 » reste la référence. `python3 saison/outils/excel_vers_donnees.py Saison.xlsx` régénère `saison/donnees.js`, puis on pousse. Penser à reporter la nouvelle version dans `saison/sw.js` (constante VERSION) pour que les téléphones rechargent.
