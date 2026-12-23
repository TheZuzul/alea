# Journal des versions

## 0.5.0 — itération 5 — 2026-12-23
- **Favoris** : tirages gardés (5 par défaut) (bouton « ☆ Garder » sur une liste, sous une liste dans son sous-dossier, et dans le jet global d'un sous-dossier), avec un nom modifiable. Nouvel onglet « Favoris » (compteur n/5) : afficher en grand, ouvrir la liste ou le sous-dossier d'origine, supprimer. Au-delà de 5 : proposition de remplacer le plus ancien.
- Les favoris sont figés (indépendants des modifications et suppressions ultérieures), stockés sur l'appareil (`ta-favoris-v1`), hors exports et hors réinitialisation.
- **Paramètres** : interrupteur « Afficher les favoris » (désactivé : onglet Favoris et boutons ☆ masqués, favoris existants conservés) ; s'il est activé, « Nombre maximum de favoris » de 1 à 20 (5 par défaut). Baisser la limite n'efface rien (message si elle est dépassée).
- Documentation FR/EN : rubrique « Favoris ».

## 0.4.0 — itération 4 — 2026-12-23
- **Suppression** en mode Création de toute liste, tout sous-dossier ou tout dossier, y compris les exemples et les données importées (auparavant seuls les dossiers et sous-dossiers créés dans l'appli pouvaient l'être). Bouton « Supprimer ce dossier » ajouté en bas d'un dossier.
- Confirmation détaillée (sous-dossiers, listes, fiches, liens concernés), puis **annulation possible** juste après (« ↶ Annuler la suppression »).
- Une liste supprimée disparaît aussi des sous-dossiers où elle était liée ; les listes liées dans un sous-dossier supprimé mais rangées ailleurs sont conservées. Retours de navigation vers un élément supprimé effacés.
- Documentation FR/EN : rubrique « Supprimer ».
- Construction GitHub : actions mises à jour (checkout v6, setup-python v6, setup-java v5, upload-artifact v6), fin des avertissements Node 20.

## 0.3.0 — itération 3 — 2026-12-13
- **Fusion sans doublons** : une liste est reconnue par son identifiant (colonne G) où qu'elle soit rangée, sinon par son titre dans le sous-dossier visé ; elle est alors remplacée sur place en gardant son identifiant. Dossiers et sous-dossiers reconnus par identifiant puis par nom. Identifiant présent deux fois dans un fichier : signalé, la seconde liste ne le reprend pas. Corrige deux doublons : modèle Excel importé plusieurs fois, ancien export réimporté après déplacement d'une liste. La couleur n'est plus effacée par une cellule vide.
- **Colonne G** conservée (identifiant : fusion, liens `[[identifiant]]`, listes liées, adresses) mais facultative pour une nouvelle liste.
- **Fiche modifiable** en mode Création : ajouter, modifier, réordonner, supprimer des rubriques (« ✎ Modifier la fiche » / « + Ajouter une fiche »).
- **Modèle Excel** : fiche du sous-dossier (ou fiche d'exemple) et cinq listes d'exemple couvrant toutes les possibilités (liste simple et lien, pondération et mise en forme, colonnes tirées séparément, 2d6, tirage alternatif avec page et deux colonnes tirées ensemble), chacune précédée d'une ligne NOTE décrivant les colonnes B à G. Lignes NOTE acceptées partout.
- Documentation : fiche, colonne G, règles de fusion, contenu du modèle.

## Construction de l'APK — 2026-12-10
- Workflow GitHub Actions `APK` : construction manuelle ou à chaque étiquette `v*`, release avec l'APK, signature par secrets du dépôt (clé de débogage sinon).
- `construire-apk.sh` / `.bat` génèrent la page de l'appli (Python) avant Gradle ; Gradle s'arrête avec un message si `assets/index.html` manque (l'APK aurait été vide).
- LISEZMOI Android et README : marche à suivre GitHub / Android Studio.

## Publication — 2026-12-10
- Dépôt GitHub `TheZuzul/alea`, licence GPL-3.0. Identifiant Android définitif : `io.github.thezuzul.alea`.
- Panneau « écrans à tester » du prototype retiré ; fichiers générés (version ordinateur, `assets/index.html`) exclus du dépôt.

## 0.2.0 — itération 2 — 2026-12-10
- **Nom sous l'icône Android** : « Aléa » (toutes langues).
- **Mode de tirage** : « Une ligne » devient « Jet global » (EN : « Global roll »).
- **Vrais dés** : la répartition en cloche n'utilise plus que des dés de 2, 4, 6, 8, 10, 12, 20 ou 100 faces, sur une plage n à n × faces (2-12 = 2d6). Le tirage uniforme reste libre (toute plage, pondération par les plages des lignes). Option **Plages décalées** (Paramètres › Création) : 0-10 = 2d6 − 2. La répartition s'affiche en notation « 2d6 ».
- **Couleur du bandeau** dans Paramètres (nuancier, couleur libre, retour au défaut) ; texte noir automatique sur fond clair ; barres système Android assorties.
- **Déplacer** un dossier (position) ou un sous-dossier (dossier et position) ; numéros recalculés. **Déplacer ou lier une liste** (Modifier la liste › Emplacement) : une liste liée s'affiche dans plusieurs sous-dossiers, compte dans leurs jets globaux, se délie sans être supprimée. Champ JSON `liens`, colonne Excel « Listes liées ».
- **CSV** en export et en import (un seul fichier, séparateur ; ou , détecté, guillemets gérés).
- **Confidentialité** : sauvegarde Android dans le cloud désactivée, Safe Browsing et statistiques de la WebView désactivés, repli CDN retiré de la version hors ligne ; contrôle automatique au build.

## 0.1.0 — itération 1 — 2026-12-10
Première version publique, dérivée d'une application personnelle de tables aléatoires (v0.4.6).
- **Données** : toutes les données de l'application d'origine sont retirées, remplacées par 8 listes d'exemple originales (FR et EN, mêmes identifiants), dans `app/donnees/`.
- **Icône** : dé ivoire sur sa face 6, incliné, sur fond vert « tapis de jeu » ; dessinée en vectoriel par `outils/build_icone.py` (adaptative + monochrome Android 13 + héritées + favicon). Couleur principale de l'appli : vert #2E6B5E.
- **Plages « min-max »** : le type de dé (« 2d6 ») est remplacé partout par la plage de la liste (« 2-12 »), calculée à partir des lignes. Nouveau champ `des` (nombre de dés additionnés, 1 = uniforme) et `desAlt` pour le tirage alternatif ; schéma JSON 2, import du schéma 1 conservé. En mode Création : répartition affichée et pourcentage de chance sous chaque numéro.
- **Langues** : tous les textes de l'interface passent dans `app/langues/fr.json` et `en.json` (240 textes, pluriels, variables). Choix de la langue dans Paramètres (langue du téléphone par défaut) ; modèle de fichier de langue à télécharger ; import de fichiers de langue personnels (repli sur le français pour les textes manquants). Les mots-clés Excel sont acceptés dans toutes les langues chargées.
- **Création** : « + Nouvelle liste » (titre, colonnes, une ligne de texte par résultat, premier numéro, dés) ; « + Ajouter une ligne » avec poids ; modifier ou supprimer une ligne (les numéros suivants sont décalés) ; « Modifier la liste » (titre, colonnes, ajout de colonne, premier numéro, répartition). Plage et répartition recalculées à chaque changement, avec message si la répartition doit repasser en uniforme.
- **Documentation** : `app/doc/aide.fr.html` et `aide.en.html`, accessibles par le bouton « Documentation d'utilisation » sous l'interrupteur Création (Paramètres). L'ancienne aide intégrée du modèle Excel est remplacée.
- Android : paquet provisoire `io.github.tablesaleatoires`, nom « Tables aléatoires » / « Random Tables », messages système FR/EN. Clés de stockage `ta-…-v1`.
