<p align="center">
  <img src="docs/icon.png" width="96" alt="FusionnerCorps icon">
</p>

<h1 align="center">FusionnerCorps</h1>

<p align="center">
  <b>Combine into new body</b> — an add-in for Autodesk Fusion<br>
  <b>Combiner en nouveau corps</b> — un complément pour Autodesk Fusion
</p>

<p align="center">
  <a href="#english">English</a> · <a href="#français">Français</a>
</p>

<p align="center">
  <img src="docs/usage.gif" width="720" alt="Combine into new body — usage">
</p>

---

## English

FusionnerCorps adds a **Combine into new body** command to Fusion, just below the built-in **Combine** command. It creates a **new body** that joins all the bodies of your design, or only the bodies you select. **The original bodies are never changed or deleted.**

### Why this add-in?

The goal is to improve Fusion's built-in **Combine › Join** command. That command merges bodies into a *target* body: the target is modified, and the *tool* bodies are deleted unless **Keep Tools** is ticked. Either way, at least one original body is lost, and you have to pick the target and the tools by hand.

FusionnerCorps builds the result as a **separate new body** and leaves **every** original body untouched. It can also take all the bodies of the design in one click, including those in sub-components.

### Features

- **Two modes**: all the solid bodies of the design (root component and every sub-component, at any depth), or only the selected bodies.
- **Keeps the original bodies**: they stay as they are. You can choose to hide them.
- **Correct positions in assemblies**: bodies inside moved or rotated components end up in the right place.
- **Speaks your language**: the interface follows Fusion's language (13 languages, English by default).
- **One undo step**: Ctrl+Z / Cmd+Z removes the whole operation.
- Works in parametric designs (the new body is placed in a *Base Feature* in the timeline) and in direct modeling.

### Installation

> The animations below are simplified illustrations. Fusion's real windows may look slightly different.

**1. Download** `FusionnerCorps.zip` from the [latest release](../../releases/latest), then extract it.

**2. Copy** the `FusionnerCorps` folder into Fusion's add-ins folder:

| System | Folder |
|---|---|
| Windows | `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns` |
| macOS | `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns` |

Keep the folder name `FusionnerCorps`: it must match the names of the `.py` and `.manifest` files inside it.

<p align="center"><img src="docs/install-1-download.gif" width="720" alt="Download, extract and copy the add-in"></p>

**3. Start the add-in** in Fusion: **UTILITIES › ADD-INS › Scripts and Add-Ins** (Shift+S). Run **FusionnerCorps** and tick **Run on Startup** so it loads every time Fusion starts.

<p align="center"><img src="docs/install-2-run.gif" width="720" alt="Run the add-in in Fusion"></p>

> **Alternative:** instead of copying the folder, you can keep it anywhere and add it from the **Scripts and Add-Ins** dialog with the **+** button.

### Usage

1. In the **Design** workspace, open **SOLID › MODIFY › Combine into new body**.
2. Choose **All bodies** or **Selected bodies**. If bodies are already selected when you open the command, it starts in selection mode.
3. Set the options, then click **OK**.

| Option | Description |
|---|---|
| Bodies to combine | *All bodies* or *Selected bodies* |
| Bodies | The bodies to combine (selection mode, at least 2) |
| Visible bodies only | Ignores hidden bodies (*All bodies* mode) |
| Hide original bodies | Hides the original bodies after the operation (they are not deleted) |
| New body name | Name of the created body |

### Good to know

- The new body is **not linked** to the original bodies: if you change them later, delete the combined body and run the command again.
- In *All bodies* mode, bodies previously created by the add-in are skipped, so they are not combined twice.
- Surface bodies and meshes are ignored. Bodies that do not touch give one body made of several separate pieces (lumps).
- If a body cannot be combined, the final message lists it and the other bodies are still combined.

### Languages

The interface follows Fusion's language: English, French, German, Spanish, Italian, Portuguese (Brazil), Polish, Czech, Turkish, Russian, Japanese, Chinese (Simplified) and Korean. Any other language falls back to English. The texts are in the `TEXTES` dictionary at the top of `FusionnerCorps.py`, and corrections are welcome.

### Uninstall

In **Scripts and Add-Ins**, stop **FusionnerCorps**, then delete the `FusionnerCorps` folder.

### How it works

Each body is copied in memory with Fusion's `TemporaryBRepManager`, moved to its position in the assembly, and joined to the others with a boolean union. The result is added to the root component, inside a Base Feature in parametric designs. The original bodies are only read.

---

## Français

FusionnerCorps ajoute la commande **Combiner en nouveau corps** dans Fusion, juste sous la commande **Combiner**. Elle crée un **nouveau corps** qui réunit tous les corps du design, ou seulement les corps sélectionnés. **Les corps d'origine ne sont jamais modifiés ni supprimés.**

### Pourquoi ce complément ?

Le but est d'améliorer la commande **Combiner › Joindre** intégrée à Fusion. Cette commande fusionne les corps dans un corps *cible* : la cible est modifiée, et les corps *outils* sont supprimés, sauf si l'option **Conserver les outils** est cochée. Dans tous les cas, au moins un corps d'origine disparaît, et il faut choisir à la main la cible et les outils.

FusionnerCorps crée le résultat dans un **nouveau corps séparé** et laisse **tous** les corps d'origine intacts. Il peut aussi prendre tous les corps du design en un clic, y compris ceux des sous-composants.

### Fonctionnalités

- **Deux modes** : tous les corps solides du design (composant racine et tous les sous-composants, à toutes les profondeurs), ou seulement les corps sélectionnés.
- **Conserve les corps d'origine** : ils restent tels quels. Tu peux choisir de les masquer.
- **Positions justes dans les assemblages** : les corps des composants déplacés ou tournés arrivent au bon endroit.
- **Parle ta langue** : l'interface suit la langue de Fusion (13 langues, anglais par défaut).
- **Une seule annulation** : Ctrl+Z / Cmd+Z annule toute l'opération.
- Fonctionne en conception paramétrique (le nouveau corps est placé dans une *fonction de base* de la chronologie) et en modélisation directe.

### Installation

> Les animations ci-dessous sont des illustrations simplifiées. Les vraies fenêtres de Fusion peuvent être un peu différentes.

**1. Télécharge** `FusionnerCorps.zip` depuis la [dernière version](../../releases/latest), puis décompresse-le.

**2. Copie** le dossier `FusionnerCorps` dans le dossier des compléments de Fusion :

| Système | Dossier |
|---|---|
| Windows | `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns` |
| macOS | `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns` |

Garde le nom de dossier `FusionnerCorps` : il doit correspondre aux noms des fichiers `.py` et `.manifest` qu'il contient.

<p align="center"><img src="docs/install-1-download.gif" width="720" alt="Télécharger, décompresser et copier le complément"></p>

**3. Lance le complément** dans Fusion : **UTILITAIRES › COMPLÉMENTS › Scripts et compléments** (Maj+S). Exécute **FusionnerCorps** et coche **Exécuter au démarrage** pour qu'il se charge à chaque lancement de Fusion.

<p align="center"><img src="docs/install-2-run.gif" width="720" alt="Lancer le complément dans Fusion"></p>

> **Autre méthode :** au lieu de copier le dossier, tu peux le garder où tu veux et l'ajouter depuis la fenêtre **Scripts et compléments** avec le bouton **+**.

### Utilisation

1. Dans l'espace de travail **Conception**, ouvre **SOLIDE › MODIFIER › Combiner en nouveau corps**.
2. Choisis **Tous les corps** ou **Corps sélectionnés**. Si des corps sont déjà sélectionnés à l'ouverture de la commande, elle démarre en mode sélection.
3. Règle les options, puis clique sur **OK**.

| Option | Description |
|---|---|
| Corps à combiner | *Tous les corps* ou *Corps sélectionnés* |
| Corps | Les corps à combiner (mode sélection, au moins 2) |
| Corps visibles uniquement | Ignore les corps masqués (mode *Tous les corps*) |
| Masquer les corps d'origine | Masque les corps d'origine après l'opération (ils ne sont pas supprimés) |
| Nom du nouveau corps | Nom du corps créé |

### Bon à savoir

- Le nouveau corps **n'est pas lié** aux corps d'origine : si tu les modifies ensuite, supprime le corps combiné et relance la commande.
- En mode *Tous les corps*, les corps déjà créés par le complément sont ignorés, pour ne pas les combiner deux fois.
- Les corps surfaciques et les maillages sont ignorés. Des corps qui ne se touchent pas donnent un seul corps composé de plusieurs morceaux séparés.
- Si un corps ne peut pas être combiné, le message final l'indique et les autres corps sont quand même combinés.

### Langues

L'interface suit la langue de Fusion : anglais, français, allemand, espagnol, italien, portugais (Brésil), polonais, tchèque, turc, russe, japonais, chinois (simplifié) et coréen. Pour toute autre langue, c'est l'anglais. Les textes se trouvent dans le dictionnaire `TEXTES`, en haut de `FusionnerCorps.py`. Les corrections sont les bienvenues.

### Désinstallation

Dans **Scripts et compléments**, arrête **FusionnerCorps**, puis supprime le dossier `FusionnerCorps`.

### Fonctionnement

Chaque corps est copié en mémoire avec le `TemporaryBRepManager` de Fusion, placé à sa position dans l'assemblage, puis uni aux autres par une opération booléenne. Le résultat est ajouté au composant racine, dans une fonction de base en conception paramétrique. Les corps d'origine sont seulement lus.

---

## License / Licence

[MIT](LICENSE). The icon and the illustrations in `docs/` are original artwork released under the same license. / L'icône et les illustrations du dossier `docs/` sont des créations originales publiées sous la même licence.

Autodesk and Fusion are trademarks of Autodesk, Inc. This project is not affiliated with or endorsed by Autodesk. / Autodesk et Fusion sont des marques d'Autodesk, Inc. Ce projet n'est ni affilié à Autodesk ni approuvé par Autodesk.
