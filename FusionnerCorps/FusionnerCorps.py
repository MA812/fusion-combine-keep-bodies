# -*- coding: utf-8 -*-
"""
FusionnerCorps — Complément (add-in) pour Autodesk Fusion

Ajoute la commande « Combiner en nouveau corps » dans le menu MODIFIER de
l'onglet SOLIDE, juste sous la commande native « Combiner ».

La commande crée un NOUVEAU corps qui est l'union :
  - soit de tous les corps solides du design (racine + tous les sous-composants),
  - soit uniquement des corps sélectionnés.
Les corps d'origine ne sont ni modifiés ni supprimés.

L'interface s'affiche dans la langue de Fusion (anglais si la langue n'est pas
traduite). Les textes peuvent être modifiés dans le dictionnaire TEXTES.
"""

import os
import traceback

import adsk.core
import adsk.fusion

# ------------------------------------------------------------------
# Identifiants
# ------------------------------------------------------------------
CMD_ID = "FusionnerCorps_CombinerNouveauCorps"
PANEL_ID = "SolidModifyPanel"                # menu MODIFIER de l'onglet SOLIDE
CONTROLE_REFERENCE = "FusionCombineCommand"  # commande native « Combiner »
ATTR_GROUPE = "FusionnerCorps"               # marque posée sur les corps créés
ATTR_NOM = "resultat"

# ------------------------------------------------------------------
# Traductions
# ------------------------------------------------------------------
TEXTES = {
    "en": {
        "cmd_name": "Combine into new body",
        "cmd_tooltip": "Creates a new body that joins several bodies, without changing the original bodies.",
        "mode_label": "Bodies to combine",
        "mode_all": "All bodies",
        "mode_sel": "Selected bodies",
        "sel_label": "Bodies",
        "sel_prompt": "Select at least 2 solid bodies",
        "visible_only": "Visible bodies only",
        "hide_orig": "Hide original bodies",
        "name_label": "New body name",
        "default_name": "Combined body",
        "feature_name": "Combine into new body",
        "no_design": "No active design. Open a design in the Design workspace.",
        "need_two": "At least 2 solid bodies are needed (found: {n}).",
        "progress_title": "Combining bodies",
        "progress_msg": "Body %v of %m",
        "cancel": "Cancel",
        "cancelled": "Operation cancelled. No body was created.",
        "failed": "The bodies could not be combined.",
        "success": "{n} bodies combined into \"{name}\".\nThe original bodies are kept.",
        "failures": "Bodies that could not be combined ({n}):",
        "others": "... and {n} more",
        "error": "Error:",
    },
    "fr": {
        "cmd_name": "Combiner en nouveau corps",
        "cmd_tooltip": "Crée un nouveau corps qui réunit plusieurs corps, sans modifier les corps d'origine.",
        "mode_label": "Corps à combiner",
        "mode_all": "Tous les corps",
        "mode_sel": "Corps sélectionnés",
        "sel_label": "Corps",
        "sel_prompt": "Sélectionnez au moins 2 corps solides",
        "visible_only": "Corps visibles uniquement",
        "hide_orig": "Masquer les corps d'origine",
        "name_label": "Nom du nouveau corps",
        "default_name": "Corps fusionné",
        "feature_name": "Combiner en nouveau corps",
        "no_design": "Aucun design actif. Ouvrez un design dans l'espace de travail Conception.",
        "need_two": "Il faut au moins 2 corps solides (trouvés : {n}).",
        "progress_title": "Combinaison des corps",
        "progress_msg": "Corps %v sur %m",
        "cancel": "Annuler",
        "cancelled": "Opération annulée. Aucun corps n'a été créé.",
        "failed": "Les corps n'ont pas pu être combinés.",
        "success": "{n} corps combinés dans « {name} ».\nLes corps d'origine sont conservés.",
        "failures": "Corps non combinés ({n}) :",
        "others": "... et {n} autres",
        "error": "Erreur :",
    },
    "de": {
        "cmd_name": "Zu neuem Körper kombinieren",
        "cmd_tooltip": "Erstellt einen neuen Körper, der mehrere Körper vereint, ohne die Originalkörper zu ändern.",
        "mode_label": "Zu kombinierende Körper",
        "mode_all": "Alle Körper",
        "mode_sel": "Ausgewählte Körper",
        "sel_label": "Körper",
        "sel_prompt": "Mindestens 2 Volumenkörper auswählen",
        "visible_only": "Nur sichtbare Körper",
        "hide_orig": "Originalkörper ausblenden",
        "name_label": "Name des neuen Körpers",
        "default_name": "Kombinierter Körper",
        "feature_name": "Zu neuem Körper kombinieren",
        "no_design": "Kein aktives Design. Öffnen Sie ein Design im Arbeitsbereich Konstruktion.",
        "need_two": "Mindestens 2 Volumenkörper erforderlich (gefunden: {n}).",
        "progress_title": "Körper werden kombiniert",
        "progress_msg": "Körper %v von %m",
        "cancel": "Abbrechen",
        "cancelled": "Vorgang abgebrochen. Es wurde kein Körper erstellt.",
        "failed": "Die Körper konnten nicht kombiniert werden.",
        "success": "{n} Körper zu „{name}“ kombiniert.\nDie Originalkörper bleiben erhalten.",
        "failures": "Nicht kombinierte Körper ({n}):",
        "others": "... und {n} weitere",
        "error": "Fehler:",
    },
    "es": {
        "cmd_name": "Combinar en cuerpo nuevo",
        "cmd_tooltip": "Crea un cuerpo nuevo que une varios cuerpos, sin modificar los cuerpos originales.",
        "mode_label": "Cuerpos que combinar",
        "mode_all": "Todos los cuerpos",
        "mode_sel": "Cuerpos seleccionados",
        "sel_label": "Cuerpos",
        "sel_prompt": "Seleccione al menos 2 cuerpos sólidos",
        "visible_only": "Solo cuerpos visibles",
        "hide_orig": "Ocultar cuerpos originales",
        "name_label": "Nombre del cuerpo nuevo",
        "default_name": "Cuerpo combinado",
        "feature_name": "Combinar en cuerpo nuevo",
        "no_design": "No hay ningún diseño activo. Abra un diseño en el espacio de trabajo Diseño.",
        "need_two": "Se necesitan al menos 2 cuerpos sólidos (encontrados: {n}).",
        "progress_title": "Combinando cuerpos",
        "progress_msg": "Cuerpo %v de %m",
        "cancel": "Cancelar",
        "cancelled": "Operación cancelada. No se ha creado ningún cuerpo.",
        "failed": "No se han podido combinar los cuerpos.",
        "success": "{n} cuerpos combinados en «{name}».\nSe conservan los cuerpos originales.",
        "failures": "Cuerpos no combinados ({n}):",
        "others": "... y {n} más",
        "error": "Error:",
    },
    "it": {
        "cmd_name": "Combina in nuovo corpo",
        "cmd_tooltip": "Crea un nuovo corpo che unisce più corpi, senza modificare i corpi originali.",
        "mode_label": "Corpi da combinare",
        "mode_all": "Tutti i corpi",
        "mode_sel": "Corpi selezionati",
        "sel_label": "Corpi",
        "sel_prompt": "Selezionare almeno 2 corpi solidi",
        "visible_only": "Solo corpi visibili",
        "hide_orig": "Nascondi i corpi originali",
        "name_label": "Nome del nuovo corpo",
        "default_name": "Corpo combinato",
        "feature_name": "Combina in nuovo corpo",
        "no_design": "Nessun progetto attivo. Aprire un progetto nell'area di lavoro Progettazione.",
        "need_two": "Sono necessari almeno 2 corpi solidi (trovati: {n}).",
        "progress_title": "Combinazione dei corpi",
        "progress_msg": "Corpo %v di %m",
        "cancel": "Annulla",
        "cancelled": "Operazione annullata. Nessun corpo è stato creato.",
        "failed": "Impossibile combinare i corpi.",
        "success": "{n} corpi combinati in «{name}».\nI corpi originali sono stati mantenuti.",
        "failures": "Corpi non combinati ({n}):",
        "others": "... e altri {n}",
        "error": "Errore:",
    },
    "pt": {
        "cmd_name": "Combinar em novo corpo",
        "cmd_tooltip": "Cria um novo corpo que une vários corpos, sem alterar os corpos originais.",
        "mode_label": "Corpos a combinar",
        "mode_all": "Todos os corpos",
        "mode_sel": "Corpos selecionados",
        "sel_label": "Corpos",
        "sel_prompt": "Selecione pelo menos 2 corpos sólidos",
        "visible_only": "Somente corpos visíveis",
        "hide_orig": "Ocultar corpos originais",
        "name_label": "Nome do novo corpo",
        "default_name": "Corpo combinado",
        "feature_name": "Combinar em novo corpo",
        "no_design": "Nenhum projeto ativo. Abra um projeto no espaço de trabalho Projeto.",
        "need_two": "São necessários pelo menos 2 corpos sólidos (encontrados: {n}).",
        "progress_title": "Combinando corpos",
        "progress_msg": "Corpo %v de %m",
        "cancel": "Cancelar",
        "cancelled": "Operação cancelada. Nenhum corpo foi criado.",
        "failed": "Não foi possível combinar os corpos.",
        "success": "{n} corpos combinados em \"{name}\".\nOs corpos originais foram mantidos.",
        "failures": "Corpos não combinados ({n}):",
        "others": "... e mais {n}",
        "error": "Erro:",
    },
    "pl": {
        "cmd_name": "Połącz w nową bryłę",
        "cmd_tooltip": "Tworzy nową bryłę łączącą kilka brył bez zmieniania brył oryginalnych.",
        "mode_label": "Bryły do połączenia",
        "mode_all": "Wszystkie bryły",
        "mode_sel": "Wybrane bryły",
        "sel_label": "Bryły",
        "sel_prompt": "Wybierz co najmniej 2 bryły",
        "visible_only": "Tylko widoczne bryły",
        "hide_orig": "Ukryj oryginalne bryły",
        "name_label": "Nazwa nowej bryły",
        "default_name": "Połączona bryła",
        "feature_name": "Połącz w nową bryłę",
        "no_design": "Brak aktywnego projektu. Otwórz projekt w środowisku Projekt.",
        "need_two": "Wymagane są co najmniej 2 bryły (znaleziono: {n}).",
        "progress_title": "Łączenie brył",
        "progress_msg": "Bryła %v z %m",
        "cancel": "Anuluj",
        "cancelled": "Operacja anulowana. Nie utworzono żadnej bryły.",
        "failed": "Nie udało się połączyć brył.",
        "success": "Połączone bryły ({n}) → „{name}”.\nOryginalne bryły zostały zachowane.",
        "failures": "Niepołączone bryły ({n}):",
        "others": "... i {n} więcej",
        "error": "Błąd:",
    },
    "cs": {
        "cmd_name": "Kombinovat do nového tělesa",
        "cmd_tooltip": "Vytvoří nové těleso spojující několik těles beze změny původních těles.",
        "mode_label": "Tělesa ke kombinaci",
        "mode_all": "Všechna tělesa",
        "mode_sel": "Vybraná tělesa",
        "sel_label": "Tělesa",
        "sel_prompt": "Vyberte alespoň 2 objemová tělesa",
        "visible_only": "Pouze viditelná tělesa",
        "hide_orig": "Skrýt původní tělesa",
        "name_label": "Název nového tělesa",
        "default_name": "Kombinované těleso",
        "feature_name": "Kombinovat do nového tělesa",
        "no_design": "Žádný aktivní návrh. Otevřete návrh v pracovním prostoru Návrh.",
        "need_two": "Jsou potřeba alespoň 2 objemová tělesa (nalezeno: {n}).",
        "progress_title": "Kombinování těles",
        "progress_msg": "Těleso %v z %m",
        "cancel": "Storno",
        "cancelled": "Operace zrušena. Nebylo vytvořeno žádné těleso.",
        "failed": "Tělesa se nepodařilo zkombinovat.",
        "success": "Zkombinovaná tělesa ({n}) → „{name}“.\nPůvodní tělesa zůstala zachována.",
        "failures": "Nezkombinovaná tělesa ({n}):",
        "others": "... a dalších {n}",
        "error": "Chyba:",
    },
    "tr": {
        "cmd_name": "Yeni gövdede birleştir",
        "cmd_tooltip": "Orijinal gövdeleri değiştirmeden birden fazla gövdeyi birleştiren yeni bir gövde oluşturur.",
        "mode_label": "Birleştirilecek gövdeler",
        "mode_all": "Tüm gövdeler",
        "mode_sel": "Seçili gövdeler",
        "sel_label": "Gövdeler",
        "sel_prompt": "En az 2 katı gövde seçin",
        "visible_only": "Yalnızca görünür gövdeler",
        "hide_orig": "Orijinal gövdeleri gizle",
        "name_label": "Yeni gövdenin adı",
        "default_name": "Birleştirilmiş gövde",
        "feature_name": "Yeni gövdede birleştir",
        "no_design": "Etkin tasarım yok. Tasarım çalışma alanında bir tasarım açın.",
        "need_two": "En az 2 katı gövde gerekli (bulunan: {n}).",
        "progress_title": "Gövdeler birleştiriliyor",
        "progress_msg": "Gövde %v / %m",
        "cancel": "İptal",
        "cancelled": "İşlem iptal edildi. Hiçbir gövde oluşturulmadı.",
        "failed": "Gövdeler birleştirilemedi.",
        "success": "{n} gövde \"{name}\" içinde birleştirildi.\nOrijinal gövdeler korundu.",
        "failures": "Birleştirilemeyen gövdeler ({n}):",
        "others": "... ve {n} tane daha",
        "error": "Hata:",
    },
    "ru": {
        "cmd_name": "Объединить в новое тело",
        "cmd_tooltip": "Создает новое тело, объединяющее несколько тел, не изменяя исходные тела.",
        "mode_label": "Тела для объединения",
        "mode_all": "Все тела",
        "mode_sel": "Выбранные тела",
        "sel_label": "Тела",
        "sel_prompt": "Выберите не менее 2 твердых тел",
        "visible_only": "Только видимые тела",
        "hide_orig": "Скрыть исходные тела",
        "name_label": "Имя нового тела",
        "default_name": "Объединенное тело",
        "feature_name": "Объединить в новое тело",
        "no_design": "Нет активного проекта. Откройте проект в рабочем пространстве «Проектирование».",
        "need_two": "Требуется не менее 2 твердых тел (найдено: {n}).",
        "progress_title": "Объединение тел",
        "progress_msg": "Тело %v из %m",
        "cancel": "Отмена",
        "cancelled": "Операция отменена. Тело не создано.",
        "failed": "Не удалось объединить тела.",
        "success": "Объединено тел: {n} → «{name}».\nИсходные тела сохранены.",
        "failures": "Тела, которые не удалось объединить ({n}):",
        "others": "... и еще {n}",
        "error": "Ошибка:",
    },
    "ja": {
        "cmd_name": "新しいボディに結合",
        "cmd_tooltip": "元のボディを変更せずに、複数のボディを結合した新しいボディを作成します。",
        "mode_label": "結合するボディ",
        "mode_all": "すべてのボディ",
        "mode_sel": "選択したボディ",
        "sel_label": "ボディ",
        "sel_prompt": "ソリッド ボディを 2 つ以上選択してください",
        "visible_only": "表示されているボディのみ",
        "hide_orig": "元のボディを非表示",
        "name_label": "新しいボディの名前",
        "default_name": "結合ボディ",
        "feature_name": "新しいボディに結合",
        "no_design": "アクティブなデザインがありません。デザイン作業スペースでデザインを開いてください。",
        "need_two": "ソリッド ボディが 2 つ以上必要です (検出数: {n})。",
        "progress_title": "ボディを結合中",
        "progress_msg": "ボディ %v / %m",
        "cancel": "キャンセル",
        "cancelled": "操作はキャンセルされました。ボディは作成されていません。",
        "failed": "ボディを結合できませんでした。",
        "success": "{n} 個のボディを「{name}」に結合しました。\n元のボディは保持されています。",
        "failures": "結合できなかったボディ ({n}):",
        "others": "... 他 {n} 個",
        "error": "エラー:",
    },
    "zh": {
        "cmd_name": "合并到新实体",
        "cmd_tooltip": "创建一个合并多个实体的新实体，不修改原始实体。",
        "mode_label": "要合并的实体",
        "mode_all": "所有实体",
        "mode_sel": "选定的实体",
        "sel_label": "实体",
        "sel_prompt": "请至少选择 2 个实体",
        "visible_only": "仅可见实体",
        "hide_orig": "隐藏原始实体",
        "name_label": "新实体名称",
        "default_name": "合并实体",
        "feature_name": "合并到新实体",
        "no_design": "没有活动的设计。请在“设计”工作空间中打开一个设计。",
        "need_two": "至少需要 2 个实体 (找到: {n})。",
        "progress_title": "正在合并实体",
        "progress_msg": "实体 %v / %m",
        "cancel": "取消",
        "cancelled": "操作已取消。未创建任何实体。",
        "failed": "无法合并实体。",
        "success": "已将 {n} 个实体合并为“{name}”。\n原始实体已保留。",
        "failures": "未能合并的实体 ({n}):",
        "others": "... 以及另外 {n} 个",
        "error": "错误:",
    },
    "ko": {
        "cmd_name": "새 바디로 결합",
        "cmd_tooltip": "원래 바디를 변경하지 않고 여러 바디를 결합한 새 바디를 만듭니다.",
        "mode_label": "결합할 바디",
        "mode_all": "모든 바디",
        "mode_sel": "선택한 바디",
        "sel_label": "바디",
        "sel_prompt": "솔리드 바디를 2개 이상 선택하십시오",
        "visible_only": "표시된 바디만",
        "hide_orig": "원래 바디 숨기기",
        "name_label": "새 바디 이름",
        "default_name": "결합된 바디",
        "feature_name": "새 바디로 결합",
        "no_design": "활성 디자인이 없습니다. 디자인 작업공간에서 디자인을 여십시오.",
        "need_two": "솔리드 바디가 2개 이상 필요합니다(찾은 수: {n}).",
        "progress_title": "바디 결합 중",
        "progress_msg": "바디 %v / %m",
        "cancel": "취소",
        "cancelled": "작업이 취소되었습니다. 바디가 작성되지 않았습니다.",
        "failed": "바디를 결합할 수 없습니다.",
        "success": "바디 {n}개를 \"{name}\"(으)로 결합했습니다.\n원래 바디는 유지됩니다.",
        "failures": "결합하지 못한 바디({n}):",
        "others": "... 외 {n}개",
        "error": "오류:",
    },
}

# Mots-clés présents dans les noms de l'énumération adsk.core.UserLanguages
_MOTS_LANGUES = [
    ("chinese", "zh"), ("czech", "cs"), ("english", "en"), ("french", "fr"),
    ("german", "de"), ("italian", "it"), ("japanese", "ja"), ("korean", "ko"),
    ("polish", "pl"), ("portuguese", "pt"), ("russian", "ru"), ("spanish", "es"),
    ("turkish", "tr"),
]

# Noms par défaut de toutes les langues (pour ne pas refusionner un ancien résultat)
_NOMS_PAR_DEFAUT = {t["default_name"] for t in TEXTES.values()}

# ------------------------------------------------------------------
# Variables globales
# ------------------------------------------------------------------
_app = None
_ui = None
_handlers = []  # les gestionnaires d'événements doivent rester en mémoire
_T = TEXTES["en"]


# ------------------------------------------------------------------
# Langue
# ------------------------------------------------------------------
def detecter_langue():
    """Retourne le code de la langue de l'interface de Fusion ('fr', 'en', ...)."""
    try:
        valeur = _app.preferences.generalPreferences.userLanguage
        for nom in dir(adsk.core.UserLanguages):
            if nom.startswith("_"):
                continue
            try:
                if getattr(adsk.core.UserLanguages, nom) != valeur:
                    continue
            except Exception:
                continue
            nom_min = nom.lower()
            for mot, code in _MOTS_LANGUES:
                if mot in nom_min:
                    return code
    except Exception:
        pass
    return "en"


def charger_textes(code):
    base = dict(TEXTES["en"])
    base.update(TEXTES.get(code, {}))
    return base


# ------------------------------------------------------------------
# Collecte des corps
# ------------------------------------------------------------------
def _est_ancien_resultat(corps, nom_resultat):
    """Vrai si le corps a été créé par ce complément (ou porte un nom de résultat)."""
    try:
        natif = corps.nativeObject or corps
        if natif.attributes.itemByName(ATTR_GROUPE, ATTR_NOM):
            return True
    except Exception:
        pass
    nom = corps.name
    if nom_resultat and nom.startswith(nom_resultat):
        return True
    return any(nom.startswith(n) for n in _NOMS_PAR_DEFAUT)


def collecter_tous(racine, seulement_visibles, nom_resultat):
    """Tous les corps solides du design (racine + sous-composants à toutes profondeurs)."""
    def accepter(c):
        if not c.isSolid:
            return False
        if seulement_visibles and not c.isVisible:
            return False
        return not _est_ancien_resultat(c, nom_resultat)

    liste = [c for c in racine.bRepBodies if accepter(c)]
    for occ in racine.allOccurrences:
        liste.extend(c for c in occ.bRepBodies if accepter(c))
    return liste


def infos_corps(corps):
    """(libellé, corps natif à copier, transformation vers l'assemblage ou None)."""
    occ = corps.assemblyContext
    if occ:
        return ("{} / {}".format(occ.fullPathName, corps.name),
                corps.nativeObject or corps,
                occ.transform2)
    return (corps.name, corps, None)


# ------------------------------------------------------------------
# Fusion
# ------------------------------------------------------------------
def fusionner(liste_corps, nom_resultat, masquer_originaux):
    design = adsk.fusion.Design.cast(_app.activeProduct)
    racine = design.rootComponent
    gestionnaire = adsk.fusion.TemporaryBRepManager.get()

    progression = _ui.createProgressDialog()
    progression.cancelButtonText = _T["cancel"]
    progression.isBackgroundTranslucent = False
    progression.show(_T["progress_title"], _T["progress_msg"], 0, len(liste_corps))

    resultat = None
    nb_fusionnes = 0
    echecs = []
    try:
        for i, corps in enumerate(liste_corps):
            if progression.wasCancelled:
                progression.hide()
                _ui.messageBox(_T["cancelled"])
                return

            libelle, natif, transfo = infos_corps(corps)
            try:
                copie = gestionnaire.copy(natif)
                if transfo is not None:
                    gestionnaire.transform(copie, transfo)
                if resultat is None:
                    resultat = copie
                    nb_fusionnes = 1
                elif gestionnaire.booleanOperation(
                        resultat, copie, adsk.fusion.BooleanTypes.UnionBooleanType):
                    nb_fusionnes += 1
                else:
                    echecs.append(libelle)
            except Exception:
                echecs.append(libelle)

            progression.progressValue = i + 1
            adsk.doEvents()
    finally:
        progression.hide()

    if resultat is None or nb_fusionnes < 2:
        _ui.messageBox(_T["failed"])
        return

    # Ajout du nouveau corps dans le composant racine
    if design.designType == adsk.fusion.DesignTypes.ParametricDesignType:
        fonction_base = racine.features.baseFeatures.add()
        fonction_base.startEdit()
        racine.bRepBodies.add(resultat, fonction_base)
        fonction_base.finishEdit()
        fonction_base.name = _T["feature_name"]
        nouveaux = list(fonction_base.bodies)
    else:
        nouveaux = [racine.bRepBodies.add(resultat)]

    for n, corps in enumerate(nouveaux):
        corps.name = nom_resultat if n == 0 else "{} {}".format(nom_resultat, n + 1)
        try:
            corps.attributes.add(ATTR_GROUPE, ATTR_NOM, "1")
        except Exception:
            pass

    if masquer_originaux:
        for corps in liste_corps:
            try:
                corps.isLightBulbOn = False
            except Exception:
                pass

    message = _T["success"].format(n=nb_fusionnes, name=nom_resultat)
    if echecs:
        message += "\n\n" + _T["failures"].format(n=len(echecs)) + "\n- " + "\n- ".join(echecs[:20])
        if len(echecs) > 20:
            message += "\n" + _T["others"].format(n=len(echecs) - 20)
    _ui.messageBox(message)


# ------------------------------------------------------------------
# Fenêtre de la commande
# ------------------------------------------------------------------
def _mode_selection(inputs):
    return inputs.itemById("mode").selectedItem.index == 1


def _appliquer_mode(inputs):
    mode_sel = _mode_selection(inputs)
    selection = inputs.itemById("corps")
    selection.isVisible = mode_sel
    selection.setSelectionLimits(2 if mode_sel else 0, 0)
    inputs.itemById("visibles").isVisible = not mode_sel


class CommandCreatedHandler(adsk.core.CommandCreatedEventHandler):
    def notify(self, args):
        try:
            cmd = args.command
            inputs = cmd.commandInputs

            # Si des corps sont déjà sélectionnés, on démarre en mode « sélection »
            pre_selection = False
            for i in range(_ui.activeSelections.count):
                if adsk.fusion.BRepBody.cast(_ui.activeSelections.item(i).entity):
                    pre_selection = True
                    break

            mode = inputs.addDropDownCommandInput(
                "mode", _T["mode_label"], adsk.core.DropDownStyles.TextListDropDownStyle)
            mode.listItems.add(_T["mode_all"], not pre_selection, "")
            mode.listItems.add(_T["mode_sel"], pre_selection, "")

            selection = inputs.addSelectionInput("corps", _T["sel_label"], _T["sel_prompt"])
            selection.addSelectionFilter("SolidBodies")
            selection.tooltip = _T["sel_prompt"]

            inputs.addBoolValueInput("visibles", _T["visible_only"], True, "", False)
            inputs.addBoolValueInput("masquer", _T["hide_orig"], True, "", False)
            inputs.addStringValueInput("nom", _T["name_label"], _T["default_name"])

            _appliquer_mode(inputs)

            for evenement, gestionnaire in (
                    (cmd.execute, ExecuteHandler()),
                    (cmd.inputChanged, InputChangedHandler()),
                    (cmd.validateInputs, ValidateInputsHandler())):
                evenement.add(gestionnaire)
                _handlers.append(gestionnaire)
        except Exception:
            _ui.messageBox("{}\n{}".format(_T["error"], traceback.format_exc()))


class InputChangedHandler(adsk.core.InputChangedEventHandler):
    def notify(self, args):
        try:
            if args.input.id == "mode":
                _appliquer_mode(args.inputs)
        except Exception:
            _ui.messageBox("{}\n{}".format(_T["error"], traceback.format_exc()))


class ValidateInputsHandler(adsk.core.ValidateInputsEventHandler):
    def notify(self, args):
        try:
            inputs = args.inputs
            valide = bool(inputs.itemById("nom").value.strip())
            if _mode_selection(inputs):
                valide = valide and inputs.itemById("corps").selectionCount >= 2
            args.areInputsValid = valide
        except Exception:
            args.areInputsValid = False


class ExecuteHandler(adsk.core.CommandEventHandler):
    def notify(self, args):
        try:
            design = adsk.fusion.Design.cast(_app.activeProduct)
            if not design:
                _ui.messageBox(_T["no_design"])
                return

            inputs = args.command.commandInputs
            nom_resultat = inputs.itemById("nom").value.strip() or _T["default_name"]
            masquer = inputs.itemById("masquer").value

            if _mode_selection(inputs):
                selection = inputs.itemById("corps")
                liste = []
                for i in range(selection.selectionCount):
                    corps = adsk.fusion.BRepBody.cast(selection.selection(i).entity)
                    if corps and corps.isSolid:
                        liste.append(corps)
            else:
                liste = collecter_tous(design.rootComponent,
                                       inputs.itemById("visibles").value,
                                       nom_resultat)

            if len(liste) < 2:
                _ui.messageBox(_T["need_two"].format(n=len(liste)))
                return

            fusionner(liste, nom_resultat, masquer)
        except Exception:
            _ui.messageBox("{}\n{}".format(_T["error"], traceback.format_exc()))


# ------------------------------------------------------------------
# Démarrage / arrêt du complément
# ------------------------------------------------------------------
def run(context):
    global _app, _ui, _T
    try:
        _app = adsk.core.Application.get()
        _ui = _app.userInterface
        _T = charger_textes(detecter_langue())

        # Nettoyage d'une éventuelle version précédente
        _supprimer_interface()

        # Icônes : dossier « resources » à côté de ce fichier. S'il manque,
        # la commande est créée sans icône au lieu de provoquer une erreur.
        dossier_icones = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resources")
        if not (os.path.isfile(os.path.join(dossier_icones, "16x16.png"))
                and os.path.isfile(os.path.join(dossier_icones, "32x32.png"))):
            dossier_icones = ""
        try:
            cmd_def = _ui.commandDefinitions.addButtonDefinition(
                CMD_ID, _T["cmd_name"], _T["cmd_tooltip"], dossier_icones)
        except RuntimeError:
            cmd_def = _ui.commandDefinitions.addButtonDefinition(
                CMD_ID, _T["cmd_name"], _T["cmd_tooltip"], "")

        on_created = CommandCreatedHandler()
        cmd_def.commandCreated.add(on_created)
        _handlers.append(on_created)

        panneau = _ui.allToolbarPanels.itemById(PANEL_ID)
        if panneau:
            if panneau.controls.itemById(CONTROLE_REFERENCE):
                # Juste sous « Combiner »
                controle = panneau.controls.addCommand(cmd_def, CONTROLE_REFERENCE, False)
            else:
                controle = panneau.controls.addCommand(cmd_def)
            controle.isPromoted = False
    except Exception:
        if _ui:
            _ui.messageBox("{}\n{}".format(_T["error"], traceback.format_exc()))


def _supprimer_interface():
    panneau = _ui.allToolbarPanels.itemById(PANEL_ID)
    if panneau:
        controle = panneau.controls.itemById(CMD_ID)
        if controle:
            controle.deleteMe()
    cmd_def = _ui.commandDefinitions.itemById(CMD_ID)
    if cmd_def:
        cmd_def.deleteMe()


def stop(context):
    try:
        if _ui:
            _supprimer_interface()
        _handlers.clear()
    except Exception:
        if _ui:
            _ui.messageBox("{}\n{}".format(_T["error"], traceback.format_exc()))
