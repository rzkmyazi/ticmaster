# -*- coding: utf-8 -*-
"""Modèles de données — TIC MASTER."""
import re
import unicodedata
from datetime import datetime, timezone, timedelta

from werkzeug.security import check_password_hash, generate_password_hash

from .extensions import db
from .security.hashing import hash_password, verify_password, needs_rehash

ROLE_SUPER_ADMIN = "super_admin"
ROLE_ADMIN = "admin"
ROLE_USER = "user"
#: Build 1.040.0 — étudiant du parcours allemand. Son niveau (A1, A2, B1 ou B2)
#: vit dans `User.deutsch_level` ; ses autorisations exceptionnelles dans
#: `DeutschPermission`. Rien d'autre de son compte ne change.
ROLE_DEUTSCH = "deutsch"
ROLES = (ROLE_SUPER_ADMIN, ROLE_ADMIN, ROLE_USER, ROLE_DEUTSCH)
ROLE_LABELS = {
    ROLE_SUPER_ADMIN: "Super Admin",
    ROLE_ADMIN: "Admin",
    ROLE_USER: "Élève",
    ROLE_DEUTSCH: "Étudiant Deutsch",
}
ROLE_LABELS_LONG = {
    ROLE_SUPER_ADMIN: "Super Administrateur",
    ROLE_ADMIN: "Administrateur",
    ROLE_USER: "Élève",
    ROLE_DEUTSCH: "Étudiant Deutsch",
}

#: Les quatre niveaux d'allemand proposés à la création d'un compte.
NIVEAUX_DEUTSCH = ("A1", "A2", "B1", "B2")
NIVEAUX_DEUTSCH_LABELS = {
    "A1": "🇩🇪 Deutsch A1 — Débutant",
    "A2": "🇩🇪 Deutsch A2 — Élémentaire",
    "B1": "🇩🇪 Deutsch B1 — Intermédiaire",
    "B2": "🇩🇪 Deutsch B2 — Intermédiaire avancé",
}

# ---------------------------------------------------------------------------
# Informations de classe (dossier scolaire de l'élève)
# ---------------------------------------------------------------------------
GENDERS = {"garcon": "Garçon", "fille": "Fille"}
#: Groupes proposés par défaut (le super administrateur peut en créer d'autres : 4, 5…)
GROUPS = (1, 2, 3)
#: V3.3 — Les niveaux scolaires : du collège au lycée. Ils remplacent les
#: anciens « débutant / intermédiaire / avancé » (qui dataient du temps où la
#: plateforme ne parlait que de TIC). Un cours appartient à **un** niveau ; un
#: élève ne voit et n'ouvre que les cours de son niveau, plus ceux ouverts à
#: tous les niveaux.
SCHOOL_LEVELS = ("6ème", "5ème", "4ème", "3ème", "2nde", "1ère", "Terminale")
DEFAULT_LEVELS = SCHOOL_LEVELS

#: Anciennes valeurs conservées en base : **aucune donnée supprimée**. Elles sont
#: désormais lues comme « tous les niveaux » et la fiche du cours propose de les
#: remplacer par un vrai niveau.
LEGACY_LEVELS = ("débutant", "intermédiaire", "avancé")

#: Libellé d'un cours qui s'adresse à tous les niveaux.
LEVEL_ALL_LABEL = "Tous niveaux"


#: Écritures tolérées d'un même niveau (« 6eme », « 6e », « sixième »…). Les
#: professeurs tapent souvent sans accent : on accepte, puis on range.
_LEVEL_ALIASES = {
    "6": "6ème", "6e": "6ème", "6eme": "6ème", "6ieme": "6ème", "sixieme": "6ème",
    "5": "5ème", "5e": "5ème", "5eme": "5ème", "5ieme": "5ème", "cinquieme": "5ème",
    "4": "4ème", "4e": "4ème", "4eme": "4ème", "4ieme": "4ème", "quatrieme": "4ème",
    "3": "3ème", "3e": "3ème", "3eme": "3ème", "3ieme": "3ème", "troisieme": "3ème",
    "2": "2nde", "2nde": "2nde", "2de": "2nde", "2nd": "2nde", "seconde": "2nde",
    "1": "1ère", "1ere": "1ère", "1re": "1ère", "1e": "1ère", "1iere": "1ère",
    "premiere": "1ère",
    "t": "Terminale", "tle": "Terminale", "term": "Terminale", "terminale": "Terminale",
}


def level_key(value) -> str:
    """Forme comparable d'un niveau : sans accent, sans espace, en minuscules."""
    texte = unicodedata.normalize("NFKD", value) if isinstance(value, str) else ""
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    return texte.strip().lower().replace(" ", "").replace("-", "").replace(".", "")


def normalize_level(value) -> str:
    """Le niveau scolaire reconnu, sinon ``""`` (= tous les niveaux).

    Une valeur ancienne (« débutant »…), vide ou inconnue ne bloque personne :
    elle est lue comme « tous les niveaux », ce qui évite de rendre invisibles
    les cours créés avant la V3.3.

    Les écritures proches sont acceptées : « 6eme », « 6e », « sixième »,
    « 2de », « 1ere », « Tle », « première »… donnent le niveau officiel.
    """
    if not isinstance(value, str):
        return ""
    texte = value.strip()
    if texte in SCHOOL_LEVELS:
        return texte
    return _LEVEL_ALIASES.get(level_key(texte), "")

STATUS_ACTIVE = "active"

#: Motif d'e-mail volontairement simple : on vérifie la FORME, la vraie preuve
#: est l'envoi d'un message (le mailer de la plateforme le fait quand il est réglé).
EMAIL_SIMPLE = re.compile(r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$")
STATUS_SUSPENDED = "suspended"
STATUS_DISABLED = "disabled"


def utcnow() -> datetime:
    """Date UTC naïve (compatible SQLite et PostgreSQL)."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


# Le « h » est traité comme muet (« d'Histoire-Géographie »), usage scolaire courant.
VOYELLES = "aeiouyhàâäéèêëîïôöùûü"

def de_la_matiere(nom: str) -> str:
    """« de SVT » mais « d'EPS », « d'Histoire-Géographie » : élision devant voyelle."""
    propre = (nom or "").strip()
    if not propre:
        return ""
    return f"d'{propre}" if propre[0].lower() in VOYELLES else f"de {propre}"


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    email = db.Column(db.String(190), unique=True, nullable=True, index=True)
    full_name = db.Column(db.String(160), nullable=False, default="")
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default=ROLE_USER, index=True)
    #: Build 1.040.0 — niveau principal d'un étudiant Deutsch (A1, A2, B1, B2).
    #: NULL pour tous les autres comptes : leur comportement ne change pas.
    deutsch_level = db.Column(db.String(4), index=True)
    status = db.Column(db.String(20), nullable=False, default=STATUS_ACTIVE, index=True)
    must_change_password = db.Column(db.Boolean, nullable=False, default=True)
    bio = db.Column(db.Text, nullable=False, default="")
    avatar_color = db.Column(db.String(16), nullable=False, default="#22d3ee")

    # ---- dossier scolaire (renseigné à l'inscription de l'élève) ----
    last_name = db.Column(db.String(80), default="")
    first_name = db.Column(db.String(80), default="")
    pseudo = db.Column(db.String(64), default="")
    class_number = db.Column(db.Integer)          # numéro dans la liste de classe
    study_level = db.Column(db.String(60), default="")
    gender = db.Column(db.String(12), default="")  # garcon / fille
    class_group = db.Column(db.Integer)            # numéro de groupe choisi par le super admin (1, 2, 3, 4…)
    avatar_filename = db.Column(db.String(255), default="")  # photo de profil envoyée
    avatar_data = db.Column(db.LargeBinary)                  # copie en base : survit aux redéploiements

    # ---- V3.1 : matière (rôle) du professeur -----------------------------
    # Nommée **uniquement** par le super administrateur au moment où il crée le
    # compte administrateur : « Professeur de SVT », « Professeur d'EPS »…
    # Le fondateur n'est pas concerné (il voit tout l'établissement).
    # `use_alter` : `subjects.created_by` pointe déjà vers `users`, la contrainte
    # est donc croisée. Elle est ajoutée après coup sur PostgreSQL et ignorée
    # par SQLite (qui ne sait pas modifier une table), ce qui garde l'ordre de
    # création/suppression des tables parfaitement stable.
    professor_subject_id = db.Column(
        db.Integer,
        db.ForeignKey("subjects.id", ondelete="SET NULL", use_alter=True,
                      name="fk_users_professor_subject"),
        index=True)

    created_at = db.Column(db.DateTime, nullable=False, default=utcnow)
    last_login_at = db.Column(db.DateTime)
    last_seen_at = db.Column(db.DateTime)
    password_changed_at = db.Column(db.DateTime, default=utcnow)

    failed_attempts = db.Column(db.Integer, nullable=False, default=0)
    locked_until = db.Column(db.DateTime)
    #: Préférences d'affichage de la personne (JSON) : thème, bannières de
    #: notification… Enregistrées en base pour suivre le compte d'un appareil
    #: à l'autre ; le navigateur garde aussi sa copie locale (instantané).
    prefs = db.Column(db.Text, default="{}")

    # relations
    auth_sessions = db.relationship("AuthSession", back_populates="user", cascade="all, delete-orphan")
    progress = db.relationship("LessonProgress", back_populates="user", cascade="all, delete-orphan")
    attempts = db.relationship("Attempt", back_populates="user", cascade="all, delete-orphan",
                               foreign_keys="Attempt.user_id")
    professor_subject = db.relationship("Subject", foreign_keys=[professor_subject_id])

    # ---- helpers -------------------------------------------------------
    # ------------------------- Préférences d'affichage -------------------
    def get_prefs(self) -> dict:
        import json

        try:
            data = json.loads(self.prefs or "{}")
        except (TypeError, ValueError):
            return {}
        return data if isinstance(data, dict) else {}

    def get_pref(self, key: str, default=None):
        return self.get_prefs().get(key, default)

    def set_pref(self, key: str, value) -> None:
        import json

        data = self.get_prefs()
        data[key] = value
        self.prefs = json.dumps(data, ensure_ascii=False)

    @property
    def theme_pref(self) -> str:
        theme = str(self.get_pref("theme", "") or "")
        return theme if theme in ("dark", "light") else ""

    @property
    def banner_notifications(self) -> bool:
        return bool(self.get_pref("banner", True))

    @property
    def subject_label(self) -> str:
        """La matière du professeur, telle qu'elle s'affiche (« SVT »)."""
        if self.professor_subject is None:
            return ""
        return self.professor_subject.name or ""

    @property
    def professor_title(self) -> str:
        """« Professeur de SVT », « Professeur d'EPS » — ou l'attente si rien n'est nommé."""
        label = self.subject_label
        return f"Professeur {de_la_matiere(label)}" if label else "Professeur (matière non attribuée)"

    @property
    def professor_role(self) -> str:
        """Même titre en minuscule, pour l'insérer dans une phrase."""
        titre = self.professor_title
        return titre[:1].lower() + titre[1:]

    @property
    def is_super_admin(self) -> bool:
        return self.role == ROLE_SUPER_ADMIN

    @property
    def is_admin(self) -> bool:
        return self.role in (ROLE_SUPER_ADMIN, ROLE_ADMIN)

    @property
    def is_active_account(self) -> bool:
        return self.status == STATUS_ACTIVE

    @property
    def is_deutsch(self) -> bool:
        """Étudiant du parcours allemand : espace restreint à l'allemand."""
        return self.role == ROLE_DEUTSCH

    @property
    def deutsch_label(self) -> str:
        """« 🇩🇪 Deutsch A1 — Débutant » (ou le rôle habituel)."""
        if not self.is_deutsch:
            return self.role_label
        return NIVEAUX_DEUTSCH_LABELS.get(self.deutsch_level or "", "🇩🇪 Deutsch (niveau à définir)")

    @property
    def role_label(self) -> str:
        return ROLE_LABELS.get(self.role, self.role)

    # ---- dossier scolaire ------------------------------------------------
    @property
    def gender_label(self) -> str:
        return GENDERS.get(self.gender or "", "")

    @property
    def group_label(self) -> str:
        return f"Groupe {self.class_group}" if self.class_group else ""

    @property
    def display_name(self) -> str:
        """Nom à afficher : nom complet, sinon pseudo, sinon identifiant."""
        return (self.full_name or self.pseudo or self.username or "?").strip()

    @property
    def class_label(self) -> str:
        """Résumé lisible du dossier : niveau · groupe · n°."""
        parts = [part for part in (self.study_level, self.group_label,
                                   f"N° {self.class_number}" if self.class_number else "")
                 if part]
        return " · ".join(parts)

    @property
    def has_avatar(self) -> bool:
        return bool((self.avatar_filename or "").strip())

    @property
    def has_class_record(self) -> bool:
        return any((self.last_name, self.first_name, self.pseudo, self.class_number,
                    self.study_level, self.gender, self.class_group))

    @property
    def initials(self) -> str:
        base = (self.full_name or self.username or "?").strip()
        parts = [p for p in base.replace("-", " ").replace("_", " ").split() if p]
        if not parts:
            return "?"
        if len(parts) == 1:
            return parts[0][:2].upper()
        return (parts[0][0] + parts[-1][0]).upper()

    def set_password(self, raw: str) -> None:
        self.password_hash = hash_password(raw)
        self.password_changed_at = utcnow()

    def check_password(self, raw: str) -> bool:
        ok, rehash_needed = verify_password(self.password_hash, raw)
        if ok and rehash_needed:
            self.password_hash = hash_password(raw)
        return ok

    def is_locked(self) -> bool:
        return bool(self.locked_until and self.locked_until > utcnow())

    def is_online(self, window_seconds: int = 120) -> bool:
        if not self.last_seen_at:
            return False
        return self.last_seen_at >= utcnow() - timedelta(seconds=window_seconds)

    def to_public_dict(self) -> dict:
        return {
            "id": self.id,
            "username": self.username,
            "full_name": self.full_name,
            "role": self.role,
            "role_label": self.role_label,
            "initials": self.initials,
            "color": self.avatar_color,
            "online": self.is_online(),
        }


class AuthSession(db.Model):
    """Session serveur révocable (jeton haché stocké en base)."""
    __tablename__ = "auth_sessions"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    token_hash = db.Column(db.String(64), unique=True, nullable=False, index=True)
    created_at = db.Column(db.DateTime, nullable=False, default=utcnow)
    last_seen_at = db.Column(db.DateTime, nullable=False, default=utcnow)
    expires_at = db.Column(db.DateTime, nullable=False)
    revoked_at = db.Column(db.DateTime)
    ip = db.Column(db.String(64), default="")
    user_agent = db.Column(db.String(255), default="")

    user = db.relationship("User", back_populates="auth_sessions")

    @property
    def is_valid(self) -> bool:
        return self.revoked_at is None and self.expires_at > utcnow()


class AuditLog(db.Model):
    __tablename__ = "audit_logs"

    id = db.Column(db.Integer, primary_key=True)
    actor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), index=True)
    actor_label = db.Column(db.String(120), nullable=False, default="système")
    action = db.Column(db.String(80), nullable=False, index=True)
    target = db.Column(db.String(190), default="")
    details = db.Column(db.Text, default="")
    ip = db.Column(db.String(64), default="")
    created_at = db.Column(db.DateTime, nullable=False, default=utcnow, index=True)

    actor = db.relationship("User", foreign_keys=[actor_id])


class PasswordResetRequest(db.Model):
    __tablename__ = "password_reset_requests"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    status = db.Column(db.String(20), nullable=False, default="pending")  # pending / approved / used / rejected
    token_hash = db.Column(db.String(64), unique=True)
    expires_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, nullable=False, default=utcnow)
    handled_by = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    note = db.Column(db.String(255), default="")

    user = db.relationship("User", foreign_keys=[user_id])


class Subject(db.Model):
    """Matière enseignée (TIC, Histoire-Géographie, EPS, Anglais, Philosophie…).

    V2.4 : la plateforme n'est plus seulement un cours de TIC. Une matière
    regroupe des modules ; seuls les modules d'une matière **active** sont
    visibles par les élèves. La création d'une matière est réservée au
    SUPER ADMIN (cahier des charges : « seule la super administratrice peut
    ajouter » des cours).
    """

    __tablename__ = "subjects"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    slug = db.Column(db.String(140), unique=True, nullable=False, index=True)
    description = db.Column(db.Text, default="")
    icon = db.Column(db.String(40), default="book")        # icône SVG, emoji ou « upload »
    # V2.6 : image d'icône envoyée par le fondateur, conservée en base
    # (survit aux redéploiements de Render, comme les photos de profil).
    icon_data = db.Column(db.LargeBinary)
    icon_mime = db.Column(db.String(40), default="")
    color = db.Column(db.String(20), default="")          # teinte d'accent (facultative)
    order_index = db.Column(db.Integer, default=0)
    is_active = db.Column(db.Boolean, default=True, nullable=False, index=True)
    created_by = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    created_at = db.Column(db.DateTime, default=utcnow)

    modules = db.relationship("Module", back_populates="subject")

    @property
    def published_modules(self):
        return [m for m in self.modules if m.status == "published"]

    def __repr__(self) -> str:  # pragma: no cover - confort de débogage
        return f"<Subject {self.slug}>"


class Category(db.Model):
    """Catégorie de cours.

    V2.8 : une catégorie appartient à **une matière** (« Histoire » pour
    Histoire-Géographie, « Grammaire » pour Anglais…). `subject_id` reste
    NULLABLE : les catégories créées avant la V2.8 sont rattachées à leur
    matière au premier démarrage, et une catégorie générale reste possible.
    """
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    slug = db.Column(db.String(140), unique=True, nullable=False, index=True)
    description = db.Column(db.Text, default="")
    icon = db.Column(db.String(40), default="chip")
    order_index = db.Column(db.Integer, default=0)
    # V2.8 : matière de la catégorie (NULL = catégorie générale)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id", ondelete="SET NULL"),
                           nullable=True, index=True)

    modules = db.relationship("Module", back_populates="category")
    subject = db.relationship("Subject")


class Module(db.Model):
    __tablename__ = "modules"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(190), nullable=False)
    slug = db.Column(db.String(200), unique=True, nullable=False, index=True)
    summary = db.Column(db.Text, default="")
    description = db.Column(db.Text, default="")
    image_url = db.Column(db.String(400), default="")
    icon = db.Column(db.String(40), default="book-open")   # icône SVG, emoji ou « upload »
    # V2.6 : image d'icône du cours (emoji ou envoi depuis la galerie)
    icon_data = db.Column(db.LargeBinary)
    icon_mime = db.Column(db.String(40), default="")
    category_id = db.Column(db.Integer, db.ForeignKey("categories.id", ondelete="SET NULL"), index=True)
    # V2.4 : matière de rattachement (TIC, Histoire-Géographie, EPS…)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id", ondelete="SET NULL"), index=True)
    # V3.3 : niveau scolaire (« 6ème » … « Terminale »). Vide = tous les niveaux,
    # ce qui couvre aussi les anciennes valeurs « débutant / intermédiaire /
    # avancé » : elles restent en base, elles ne sont simplement plus proposées.
    level = db.Column(db.String(20), default="")
    order_index = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default="published", index=True)  # draft / published / archived
    estimated_minutes = db.Column(db.Integer, default=60)
    created_by = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    created_at = db.Column(db.DateTime, default=utcnow)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    category = db.relationship("Category", back_populates="modules")
    subject = db.relationship("Subject", back_populates="modules")
    lessons = db.relationship("Lesson", back_populates="module", cascade="all, delete-orphan",
                              order_by="Lesson.order_index")
    resources = db.relationship("Resource", back_populates="module", cascade="all, delete-orphan")
    exercises = db.relationship("Exercise", back_populates="module", cascade="all, delete-orphan")

    @property
    def level_key(self) -> str:
        """Le niveau du cours, ou ``""`` quand il s'adresse à tous les niveaux."""
        return normalize_level(self.level)

    @property
    def level_label(self) -> str:
        """Texte affiché : « 6ème »… ou « Tous niveaux » (valeur ancienne comprise)."""
        return self.level_key or LEVEL_ALL_LABEL

    def is_open_to(self, study_level) -> bool:
        """Ce cours est-il ouvert à ce niveau d'élève ?

        Un cours sans niveau (ou dont le niveau est une ancienne valeur) est
        ouvert à tout le monde ; sinon il faut exactement le niveau de l'élève.
        """
        cle = self.level_key
        return cle == "" or cle == (study_level or "").strip()

    @property
    def published_lessons(self):
        return [l for l in self.lessons if l.published]


class Lesson(db.Model):
    __tablename__ = "lessons"

    id = db.Column(db.Integer, primary_key=True)
    module_id = db.Column(db.Integer, db.ForeignKey("modules.id", ondelete="CASCADE"), nullable=False, index=True)
    title = db.Column(db.String(190), nullable=False)
    content = db.Column(db.Text, default="")          # contenu pédagogique (texte structuré)
    image_url = db.Column(db.String(400), default="")
    video_url = db.Column(db.String(400), default="")
    document_url = db.Column(db.String(400), default="")
    order_index = db.Column(db.Integer, default=0)
    estimated_minutes = db.Column(db.Integer, default=10)
    published = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow)

    module = db.relationship("Module", back_populates="lessons")


class Resource(db.Model):
    __tablename__ = "resources"

    id = db.Column(db.Integer, primary_key=True)
    module_id = db.Column(db.Integer, db.ForeignKey("modules.id", ondelete="CASCADE"), nullable=False, index=True)
    title = db.Column(db.String(190), nullable=False)
    url = db.Column(db.String(400), default="")
    filename = db.Column(db.String(255), default="")
    size = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=utcnow)

    module = db.relationship("Module", back_populates="resources")


class LessonProgress(db.Model):
    __tablename__ = "lesson_progress"
    __table_args__ = (db.UniqueConstraint("user_id", "lesson_id", name="uq_progress_user_lesson"),)

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    lesson_id = db.Column(db.Integer, db.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False, index=True)
    completed_at = db.Column(db.DateTime, default=utcnow)

    user = db.relationship("User", back_populates="progress")
    lesson = db.relationship("Lesson")


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    module_id = db.Column(db.Integer, db.ForeignKey("modules.id", ondelete="CASCADE"), index=True)
    title = db.Column(db.String(190), nullable=False)
    description = db.Column(db.Text, default="")
    kind = db.Column(db.String(20), default="exercise", index=True)  # exercise / exam
    term = db.Column(db.String(30), default="")                      # T1 / T2 / T3
    duration_minutes = db.Column(db.Integer, default=20)
    pass_score = db.Column(db.Integer, default=50)                   # pourcentage
    max_tab_violations = db.Column(db.Integer, default=1)
    published = db.Column(db.Boolean, default=True, nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    created_at = db.Column(db.DateTime, default=utcnow)

    module = db.relationship("Module", back_populates="exercises")
    questions = db.relationship("Question", back_populates="exercise", cascade="all, delete-orphan",
                                order_by="Question.order_index")
    attempts = db.relationship("Attempt", back_populates="exercise", cascade="all, delete-orphan")


class Question(db.Model):
    __tablename__ = "questions"

    id = db.Column(db.Integer, primary_key=True)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id", ondelete="CASCADE"), nullable=False, index=True)
    text = db.Column(db.Text, nullable=False)
    explanation = db.Column(db.Text, default="")
    points = db.Column(db.Integer, default=1)
    order_index = db.Column(db.Integer, default=0)

    exercise = db.relationship("Exercise", back_populates="questions")
    options = db.relationship("Option", back_populates="question", cascade="all, delete-orphan",
                              order_by="Option.order_index")

    @property
    def correct_option(self):
        for o in self.options:
            if o.is_correct:
                return o
        return None


class Option(db.Model):
    __tablename__ = "options"

    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(db.Integer, db.ForeignKey("questions.id", ondelete="CASCADE"), nullable=False, index=True)
    text = db.Column(db.String(400), nullable=False)
    is_correct = db.Column(db.Boolean, default=False, nullable=False)
    order_index = db.Column(db.Integer, default=0)

    question = db.relationship("Question", back_populates="options")


class Attempt(db.Model):
    __tablename__ = "attempts"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id", ondelete="CASCADE"), nullable=False, index=True)
    started_at = db.Column(db.DateTime, nullable=False, default=utcnow)
    submitted_at = db.Column(db.DateTime)
    score = db.Column(db.Integer, default=0)
    max_score = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default="in_progress", index=True)  # in_progress / submitted / eliminated
    tab_violations = db.Column(db.Integer, default=0)
    elimination_reason = db.Column(db.String(255), default="")
    last_heartbeat = db.Column(db.DateTime)
    reset_by = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    reset_at = db.Column(db.DateTime)

    user = db.relationship("User", back_populates="attempts", foreign_keys=[user_id])
    exercise = db.relationship("Exercise", back_populates="attempts")
    answers = db.relationship("Answer", back_populates="attempt", cascade="all, delete-orphan")

    @property
    def percentage(self) -> int:
        if not self.max_score:
            return 0
        return round(self.score * 100 / self.max_score)

    @property
    def passed(self) -> bool:
        return self.percentage >= (self.exercise.pass_score if self.exercise else 50)


class Answer(db.Model):
    __tablename__ = "answers"
    __table_args__ = (db.UniqueConstraint("attempt_id", "question_id", name="uq_answer_attempt_question"),)

    id = db.Column(db.Integer, primary_key=True)
    attempt_id = db.Column(db.Integer, db.ForeignKey("attempts.id", ondelete="CASCADE"), nullable=False, index=True)
    question_id = db.Column(db.Integer, db.ForeignKey("questions.id", ondelete="CASCADE"), nullable=False)
    option_id = db.Column(db.Integer, db.ForeignKey("options.id", ondelete="CASCADE"))
    is_correct = db.Column(db.Boolean, default=False)
    points_awarded = db.Column(db.Integer, default=0)
    answered_at = db.Column(db.DateTime, default=utcnow)

    attempt = db.relationship("Attempt", back_populates="answers")
    question = db.relationship("Question")
    option = db.relationship("Option")


class Announcement(db.Model):
    __tablename__ = "announcements"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(190), nullable=False)
    body = db.Column(db.Text, nullable=False)
    published = db.Column(db.Boolean, default=True, nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    created_at = db.Column(db.DateTime, default=utcnow, index=True)

    author = db.relationship("User")


class MessageRead(db.Model):
    """Accusé de lecture d'un message (une ligne par lecteur)."""
    __tablename__ = "message_reads"
    __table_args__ = (db.UniqueConstraint("message_id", "user_id", name="uq_message_read"),)

    id = db.Column(db.Integer, primary_key=True)
    message_id = db.Column(db.Integer, db.ForeignKey("messages.id", ondelete="CASCADE"),
                           nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    read_at = db.Column(db.DateTime, default=utcnow)

    message = db.relationship("Message", backref=db.backref("reads", cascade="all, delete-orphan"))
    user = db.relationship("User")


class MessageTyping(db.Model):
    """« En train d'écrire… » (build 1.034.0).

    Une ligne par personne et par salon, remise à jour au plus toutes les
    quatre secondes et expirée d'elle-même. Aucune donnée personnelle n'est
    conservée : seulement « qui écrit, dans quel salon, depuis quand ».
    """
    __tablename__ = "message_typing"
    __table_args__ = (db.UniqueConstraint("user_id", "room", name="uq_typing_user_room"),)

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    room = db.Column(db.String(60), nullable=False, index=True)
    updated_at = db.Column(db.DateTime, default=utcnow, index=True)

    user = db.relationship("User")


class Message(db.Model):
    __tablename__ = "messages"

    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    room = db.Column(db.String(60), nullable=False, index=True)   # general / dm:<min>:<max>
    recipient_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    body = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow, index=True)
    deleted = db.Column(db.Boolean, default=False, nullable=False)
    # Remis au destinataire (son navigateur a chargé la conversation)
    delivered_at = db.Column(db.DateTime, index=True)
    # Message transféré : on garde l'auteur d'origine
    forwarded_from_id = db.Column(db.Integer, db.ForeignKey("messages.id", ondelete="SET NULL"))
    # Build 1.033.0 — réponse citée : le message auquel celui-ci répond.
    # Colonne nullable : les messages existants restent valides tels quels.
    reply_to_id = db.Column(db.Integer, db.ForeignKey("messages.id", ondelete="SET NULL"))
    # V3.3 build 03 — pièce jointe (messages privés seulement) et autocollant
    attachment_kind = db.Column(db.String(12), default="")     # "" / image / fichier
    attachment_name = db.Column(db.String(160), default="")
    attachment_mime = db.Column(db.String(120), default="")
    attachment_size = db.Column(db.Integer, default=0)
    attachment_data = db.Column(db.LargeBinary)                # le fichier vit en base
    attachment_expires_at = db.Column(db.DateTime, index=True)  # > 5 Mo : effacé après 1 h
    sticker = db.Column(db.String(40), default="")              # salon général
    gift = db.Column(db.String(40), default="")                # messages privés
    # Build 1.037.0 — messages de classe adressés à CERTAINS élèves seulement.
    # "" (valeur par défaut) = toute la classe : les messages déjà en base
    # restent donc visibles par tous, sans migration de données.
    # Sinon : identifiants d'élèves séparés par des virgules (« 4,7,9 »).
    audience = db.Column(db.String(400), default="", nullable=False)

    sender = db.relationship("User", foreign_keys=[sender_id])
    recipient = db.relationship("User", foreign_keys=[recipient_id])
    forwarded_from = db.relationship("Message", remote_side=[id], foreign_keys=[forwarded_from_id])
    reply_to = db.relationship("Message", remote_side=[id], foreign_keys=[reply_to_id])
    reactions = db.relationship("MessageReaction", back_populates="message",
                                cascade="all, delete-orphan")

    # ---- réactions (V3.3 build 01) --------------------------------------
    def reaction_summary(self, user_id: int | None = None) -> list[dict]:
        """Réactions agrégées, dans l'ordre officiel des emojis."""
        counts: dict[str, int] = {}
        miennes: set[str] = set()
        for reaction in self.reactions:
            counts[reaction.kind] = counts.get(reaction.kind, 0) + 1
            if user_id is not None and reaction.user_id == user_id:
                miennes.add(reaction.kind)
        return [
            {"kind": kind, "emoji": REACTION_KINDS[kind], "label": REACTION_LABELS[kind],
             "count": counts.get(kind, 0), "mine": kind in miennes}
            for kind in REACTION_KINDS if counts.get(kind)
        ]


class ConversationPref(db.Model):
    """Build 1.037.0 — préférences d'une personne pour une conversation.

    Épingler, mettre en sourdine ou archiver sont des choix **personnels** :
    ils n'affectent ni les autres participants, ni les permissions. Une ligne
    par (personne, conversation) ; rien n'est supprimé quand on désépingle.
    """

    __tablename__ = "conversation_prefs"
    __table_args__ = (db.UniqueConstraint("user_id", "room", name="uq_conversation_pref"),)

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    room = db.Column(db.String(60), nullable=False, index=True)
    pinned = db.Column(db.Boolean, default=False, nullable=False)
    muted = db.Column(db.Boolean, default=False, nullable=False)
    archived = db.Column(db.Boolean, default=False, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    @classmethod
    def pour(cls, user_id: int, room: str):
        return cls.query.filter_by(user_id=user_id, room=room).first()

    @classmethod
    def de(cls, user_id: int) -> dict:
        """{room: prefs} pour un affichage rapide (une seule requête)."""
        return {p.room: p for p in cls.query.filter_by(user_id=user_id).all()}


class MessageReaction(db.Model):
    """V3.3 build 01 — Une réaction emoji sur un message du salon.

    Comme pour le fil d'actualité, une personne n'a qu'**une** réaction par
    message : choisir une autre réaction remplace la précédente, recliquer sur
    la même la retire.
    """

    __tablename__ = "message_reactions"
    __table_args__ = (db.UniqueConstraint("message_id", "user_id", name="uq_message_reaction"),)

    id = db.Column(db.Integer, primary_key=True)
    message_id = db.Column(db.Integer, db.ForeignKey("messages.id", ondelete="CASCADE"),
                           nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    kind = db.Column(db.String(20), nullable=False, default="love")
    created_at = db.Column(db.DateTime, default=utcnow, index=True)

    message = db.relationship("Message", back_populates="reactions")
    user = db.relationship("User")


class BattleRoom(db.Model):
    __tablename__ = "battle_rooms"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    mode = db.Column(db.String(20), nullable=False, default="solo")  # solo / group
    code = db.Column(db.String(10), unique=True, nullable=False, index=True)
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    # V2.5 : la battle porte sur une matière choisie par les élèves
    # (TIC, Histoire-Géographie, EPS, Anglais…). NULL = toutes matières.
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id", ondelete="SET NULL"), index=True)
    # Build 1.039.0 — univers de la battle : « etudiants » (le Battle
    # historique, sur les matières) ou « allemagne » (le Battle du parcours
    # Aller en Allemagne, dont les questions viennent du contenu d'allemand).
    # Valeur par défaut = historique : aucune salle existante ne change de camp.
    universe = db.Column(db.String(20), default="etudiants", nullable=False, index=True)
    # pending (demande à valider par l'administration) / lobby / running / finished / refused
    status = db.Column(db.String(20), default="pending", index=True)
    current_index = db.Column(db.Integer, default=0)
    question_count = db.Column(db.Integer, default=5)
    question_ids = db.Column(db.Text, default="")       # ids séparés par des virgules
    question_started_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=utcnow)
    finished_at = db.Column(db.DateTime)

    owner = db.relationship("User")
    subject = db.relationship("Subject")
    members = db.relationship("BattleMember", back_populates="room", cascade="all, delete-orphan")

    def qids(self):
        return [int(x) for x in (self.question_ids or "").split(",") if x.strip().isdigit()]

    def tokens(self):
        """Identifiants de questions tels qu'ils sont stockés (texte).

        Une salle « etudiants » contient des identifiants numériques ; une
        salle « allemagne » contient des références de leçon (« a1-11:0 »).
        """
        return [x.strip() for x in (self.question_ids or "").split(",") if x.strip()]


class BattleMember(db.Model):
    __tablename__ = "battle_members"
    __table_args__ = (db.UniqueConstraint("room_id", "user_id", name="uq_battle_member"),)

    id = db.Column(db.Integer, primary_key=True)
    room_id = db.Column(db.Integer, db.ForeignKey("battle_rooms.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    score = db.Column(db.Integer, default=0)
    answered_index = db.Column(db.Integer, default=-1)
    last_answer_correct = db.Column(db.Boolean)
    joined_at = db.Column(db.DateTime, default=utcnow)

    room = db.relationship("BattleRoom", back_populates="members")
    user = db.relationship("User")


class Notification(db.Model):
    """Notification destinée à un utilisateur (message, battle, annonce, note…).

    Le champ `read_at` vide signifie « non lue ». Les notifications sont
    supprimées en cascade avec le compte : aucune trace personnelle ne survit
    à une suppression RGPD.
    """
    __tablename__ = "notifications"
    __table_args__ = (
        db.Index("ix_notifications_user_read", "user_id", "read_at"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    kind = db.Column(db.String(30), nullable=False, default="system", index=True)
    title = db.Column(db.String(190), nullable=False)
    body = db.Column(db.String(400), default="")
    url = db.Column(db.String(255), default="")
    icon = db.Column(db.String(30), default="bell")
    #: Empreinte de déduplication : une même annonce, un même événement ne
    #: produit jamais deux notifications pour la même personne.
    dedupe_key = db.Column(db.String(120), default="", index=True)
    actor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False, index=True)
    read_at = db.Column(db.DateTime, index=True)

    user = db.relationship("User", foreign_keys=[user_id])
    actor = db.relationship("User", foreign_keys=[actor_id])

    @property
    def is_read(self) -> bool:
        return self.read_at is not None

    # -- Affichage : jamais de balisage, même pour les anciennes lignes ------
    @property
    def title_clean(self) -> str:
        from .text_safety import clean_title
        return clean_title(self.title or "", limit=120) or "Notification"

    @property
    def body_clean(self) -> str:
        from .text_safety import clean_text, looks_like_markup
        corps = clean_text(self.body or "", limit=280)
        if not corps and looks_like_markup(self.body or ""):
            from .notifications import CONTENU_RETIRE
            return CONTENU_RETIRE
        return corps

    @property
    def when_label(self) -> str:
        from .notifications import date_label, time_label
        return f"{date_label(self.created_at)} · {time_label(self.created_at)}".strip(" ·")


class Setting(db.Model):
    __tablename__ = "settings"

    key = db.Column(db.String(80), primary_key=True)
    value = db.Column(db.Text, default="")

    #: Cache de lecture : la table `settings` compte quelques dizaines de lignes
    #: et ne change qu'en administration. Sans ce cache, une page qui lit ses
    #: réglages un par un déclenchait des dizaines d'allers-retours (mesuré :
    #: 34 requêtes pour la seule page d'accueil).
    #:
    #: En production, plusieurs processus servent les requêtes en parallèle
    #: (gunicorn `--workers 2`). Vider le cache dans celui qui écrit ne suffit
    #: donc pas : les autres continueraient de servir l'ancienne valeur, et un
    #: passage en maintenance resterait invisible pour la moitié des visiteurs.
    #: D'où la **durée de vie** : au-delà de `DUREE_CACHE`, la valeur est relue.
    _memoire = None          # ClassVar implicite : jamais mappée en colonne
    _memoire_le = 0.0

    DUREE_CACHE = 5.0        # secondes

    @classmethod
    def charger(cls) -> dict[str, str]:
        """Tous les réglages en UNE requête, puis servis depuis la mémoire."""
        from time import monotonic

        maintenant = monotonic()
        if cls._memoire is None or (maintenant - cls._memoire_le) > cls.DUREE_CACHE:
            cls._memoire = dict(db.session.query(cls.key, cls.value).all())
            cls._memoire_le = maintenant
        return cls._memoire

    @classmethod
    def invalider(cls) -> None:
        """Oublie le cache : à appeler après toute écriture de réglages."""
        cls._memoire = None
        cls._memoire_le = 0.0

    @classmethod
    def get(cls, key: str, default: str = "") -> str:
        valeur = cls.charger().get(key)
        if valeur is not None:
            return valeur
        # Valeur absente du cache : lecture directe, au cas où une écriture
        # serait passée hors de `set()` (script, migration, commande).
        row = db.session.get(cls, key)
        return row.value if row else default

    @classmethod
    def set(cls, key: str, value: str) -> None:
        row = db.session.get(cls, key)
        if row:
            row.value = value
        else:
            db.session.add(cls(key=key, value=value))
        cls.invalider()


# ---------------------------------------------------------------------------
# Fil d'actualité du profil (publications, réactions, commentaires)
# ---------------------------------------------------------------------------
#: Réactions disponibles, dans l'ordre d'affichage.
#: V3.6 — les huit réactions demandées par le fondateur (les cinq
#: historiques restent valables : les anciennes réactions en base continuent
#: de s'afficher avec leur emoji).
REACTION_KINDS = {
    "like": "\U0001F44D",      # pouce levé — J'aime
    "love": "\u2764\ufe0f",   # cœur — J'adore
    "haha": "\U0001F602",      # rire aux larmes
    "wow": "\U0001F62E",       # waouh
    "sad": "\U0001F622",       # triste
    "bravo": "\U0001F44F",     # applaudissements
    "fist": "\U0001F44A",      # poing
    "party": "\U0001F389",     # fête
    "angry": "\U0001F621",     # colère — visage furieux
}
REACTION_LABELS = {
    "like": "J'aime",
    "love": "J'adore",
    "haha": "Haha",
    "wow": "Waouh",
    "sad": "Triste",
    "bravo": "Bravo",
    "fist": "Poing",
    "party": "Fête",
    "angry": "Colère",
}
#: Les huit réactions proposées dans l'interface (l'ordre d'affichage).
#: Les sept réactions proposées dans la barre (build 1.005.8) : J'aime, J'adore,
#: Haha, Triste, Waouh, Bravo, Colère. Les variantes historiques (`fist`,
#: `party`) restent dans REACTION_KINDS : elles continuent de s'afficher sur les
#: publications où quelqu'un les avait choisies — aucune donnée n'est perdue.
REACTION_UI = ("like", "love", "haha", "sad", "wow", "bravo", "angry")

# V3.3 build 03 — autocollants du salon général (dessinés en emoji, zéro réseau)
STICKERS = {
    "bravo": "\U0001F44F", "coeur": "\u2764\ufe0f", "feu": "\U0001F525",
    "etoile": "\u2B50", "fusee": "\U0001F680", "riz": "\U0001F389",
    "soleil": "\u2600\ufe0f", "livre": "\U0001F4DA", "ampoule": "\U0001F4A1",
    "medaille": "\U0001F3C6", "sourire": "\U0001F60A", "muscle": "\U0001F4AA",
}
STICKER_LABELS = {
    "bravo": "Bravo", "coeur": "Cœur", "feu": "Feu", "etoile": "Étoile",
    "fusee": "Fusée", "riz": "Applaudissements", "soleil": "Soleil", "livre": "Livres",
    "ampoule": "Bonne idée", "medaille": "Médaille", "sourire": "Sourire", "muscle": "Courage",
}

# Cadeaux virtuels — messages privés uniquement
GIFTS = {
    "coeur-or": ("\U0001F49B", "Cœur d'or"),
    "fleur": ("\U0001F337", "Fleur"),
    "medaille-or": ("\U0001F947", "Médaille d'or"),
    "trophee": ("\U0001F3C6", "Trophée"),
    "etoile": ("\U0001F31F", "Étoile brillante"),
    "gateau": ("\U0001F382", "Gâteau"),
    "cadeau": ("\U0001F381", "Cadeau"),
    "fusee": ("\U0001F680", "Fusée"),
}
GIFT_LABELS = {cle: libelle for cle, (_, libelle) in GIFTS.items()}

# GIF animés livrés avec l'application (aucun appel réseau)
GIFS = {
    "bravo": "Bravo !", "mdr": "MDR", "bien-joue": "Bien joué !",
    "coucou": "Coucou !", "merci": "Merci !", "top": "Top !",
    "genial": "Génial !", "courage": "Courage !",
}

#: Au-delà de cette taille, une pièce jointe est effacée définitivement après
#: `ATTACHMENT_BIG_TTL_MINUTES` minutes.
ATTACHMENT_BIG_BYTES = 5 * 1024 * 1024
ATTACHMENT_BIG_TTL_MINUTES = 60


class Post(db.Model):
    """Publication du fil d'actualité (texte, photo, ou les deux)."""

    __tablename__ = "posts"

    id = db.Column(db.Integer, primary_key=True)
    author_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    body = db.Column(db.Text, nullable=False, default="")
    image_filename = db.Column(db.String(255), default="")
    image_name = db.Column(db.String(255), default="")
    image_size = db.Column(db.Integer, default=0)
    deleted = db.Column(db.Boolean, default=False, nullable=False, index=True)
    created_at = db.Column(db.DateTime, default=utcnow, index=True)
    # --- V3.6 : réseau social éducatif « Actualités » ---
    kind = db.Column(db.String(20), default="general", index=True)   # general / pedagogie / annonce / ecole / eleve / defi
    pinned = db.Column(db.Boolean, default=False, nullable=False, index=True)
    hidden = db.Column(db.Boolean, default=False, nullable=False, index=True)
    link_url = db.Column(db.String(400), default="")
    edited_at = db.Column(db.DateTime)
    pinned_at = db.Column(db.DateTime)
    moderated_by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    moderated_reason = db.Column(db.String(200), default="")

    author = db.relationship("User", foreign_keys=[author_id])
    moderator = db.relationship("User", foreign_keys=[moderated_by_id])
    reactions = db.relationship("PostReaction", back_populates="post",
                                cascade="all, delete-orphan")
    comments = db.relationship("PostComment", back_populates="post",
                               cascade="all, delete-orphan", order_by="PostComment.created_at")

    # ---- helpers -------------------------------------------------------
    def reaction_summary(self) -> list[dict]:
        """Réactions agrégées, dans l'ordre officiel des emojis."""
        counts = {}
        for reaction in self.reactions:
            counts[reaction.kind] = counts.get(reaction.kind, 0) + 1
        return [
            {"kind": kind, "emoji": REACTION_KINDS[kind], "label": REACTION_LABELS[kind],
             "count": counts.get(kind, 0)}
            for kind in REACTION_KINDS if counts.get(kind)
        ]

    def my_reaction(self, user_id: int) -> str:
        for reaction in self.reactions:
            if reaction.user_id == user_id:
                return reaction.kind
        return ""

    def reaction_count(self) -> int:
        return len(self.reactions)


class PostReaction(db.Model):
    """Une seule réaction par personne et par publication (modifiable)."""

    __tablename__ = "post_reactions"
    __table_args__ = (db.UniqueConstraint("post_id", "user_id", name="uq_reaction_post_user"),)

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    kind = db.Column(db.String(12), nullable=False, default="love")
    created_at = db.Column(db.DateTime, default=utcnow)

    post = db.relationship("Post", back_populates="reactions")
    user = db.relationship("User")


class PostComment(db.Model):
    __tablename__ = "post_comments"

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    author_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    body = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow, index=True)
    # --- V3.6 : réponse à un commentaire et modification ---
    parent_id = db.Column(db.Integer, db.ForeignKey("post_comments.id", ondelete="CASCADE"),
                          index=True)
    edited_at = db.Column(db.DateTime)

    post = db.relationship("Post", back_populates="comments")
    author = db.relationship("User")
    parent = db.relationship("PostComment", remote_side=[id], backref="replies")


# ===========================================================================
# V3.6 build 1.005.4 — ÉVÉNEMENTS VISUELS GLOBAUX (GLOBAL THEME EVENTS)
# ---------------------------------------------------------------------------
# Un « événement visuel » est un univers graphique que le fondateur active
# temporairement pour TOUTE la plateforme. Deux tables seulement :
#
#  • `visual_themes` : le catalogue (les 7 univers fournis + les thèmes créés
#    par le fondateur). Les palettes livrées vivent dans `app/visual_events.py` ;
#    la base ne conserve QUE les personnalisations, pour ne jamais figer une
#    valeur par défaut qui évoluerait avec le code.
#  • `visual_assets` : les images téléversées (fond d'écran global, fond ou
#    icône d'un thème), stockées en base pour survivre aux redéploiements.
# ===========================================================================


class VisualTheme(db.Model):
    """Univers graphique disponible pour les ÉVÉNEMENTS VISUELS."""

    __tablename__ = "visual_themes"

    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(64), unique=True, nullable=False, index=True)
    name = db.Column(db.String(80), nullable=False, default="")
    emoji = db.Column(db.String(16), nullable=False, default="🎨")
    tagline = db.Column(db.String(140), nullable=False, default="")
    description = db.Column(db.String(400), nullable=False, default="")

    #: Personnalisations de la palette (JSON) — couleurs, rayons, ombres, fontes.
    palette = db.Column(db.Text, default="{}")
    #: Réglages annexes (JSON) — animations, effet, bandeau par défaut…
    options = db.Column(db.Text, default="{}")

    is_builtin = db.Column(db.Boolean, default=False, nullable=False)
    is_enabled = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=100, nullable=False)
    #: Thème entièrement défini par le fondateur (aucune palette livrée).
    custom = db.Column(db.Boolean, default=False, nullable=False)

    created_at = db.Column(db.DateTime, default=utcnow)
    updated_at = db.Column(db.DateTime, default=utcnow)
    created_by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))

    @staticmethod
    def data(row_value) -> dict:
        """Lecture tolérante d'une colonne JSON stockée en texte."""
        import json as _json

        if not row_value:
            return {}
        if isinstance(row_value, dict):
            return dict(row_value)
        try:
            charge = _json.loads(row_value)
        except (TypeError, ValueError):
            return {}
        return charge if isinstance(charge, dict) else {}

    def palette_dict(self) -> dict:
        return self.data(self.palette)

    def options_dict(self) -> dict:
        return self.data(self.options)


class VisualAsset(db.Model):
    """Image d'un événement visuel (fond d'écran, icône) — stockée en base."""

    __tablename__ = "visual_assets"

    id = db.Column(db.Integer, primary_key=True)
    #: ``global`` pour le fond commun, ``<clé>:bg`` ou ``<clé>:icon`` sinon.
    slot = db.Column(db.String(80), unique=True, nullable=False, index=True)
    mime = db.Column(db.String(60), default="application/octet-stream")
    filename = db.Column(db.String(190), default="")
    size = db.Column(db.Integer, default=0)
    data = db.Column(db.LargeBinary)
    updated_at = db.Column(db.DateTime, default=utcnow)


class HeroImage(db.Model):
    """V3.6 build 1.005.7 — image de la bannière d'accueil, stockée en base.

    Pourquoi en base et pas sur le disque : Render reconstruit le conteneur à
    chaque déploiement, tout fichier écrit à la main disparaît. Les octets de
    l'image vivent donc dans PostgreSQL, exactement comme les avatars et les
    images des univers visuels ; seule l'URL est calculée à l'affichage.

    Trois états, un seul à la fois pour chacun :
      * ``current``  — l'image affichée sur la page d'accueil ;
      * ``draft``    — l'image téléversée, prévisualisée, pas encore publiée ;
      * ``archive``  — les images précédentes, restaurer possibles.
    """

    __tablename__ = "hero_images"

    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.LargeBinary)
    mime = db.Column(db.String(60), default="image/webp")
    filename = db.Column(db.String(190), default="")      # nom d'origine, nettoyé
    size = db.Column(db.Integer, default=0)               # octets stockés
    original_size = db.Column(db.Integer, default=0)      # octets reçus
    width = db.Column(db.Integer, default=0)
    height = db.Column(db.Integer, default=0)
    alt = db.Column(db.String(200), default="")

    #: Cadrage (point focal en % + zoom) — séparé pour ordinateur et mobile.
    focus_x = db.Column(db.Integer, default=50)
    focus_y = db.Column(db.Integer, default=50)
    zoom = db.Column(db.Integer, default=100)
    focus_x_mobile = db.Column(db.Integer, default=50)
    focus_y_mobile = db.Column(db.Integer, default=50)
    zoom_mobile = db.Column(db.Integer, default=100)

    status = db.Column(db.String(12), default="draft", index=True)
    created_at = db.Column(db.DateTime, default=utcnow)
    created_by = db.Column(db.String(64), default="")
    published_at = db.Column(db.DateTime)

    def __repr__(self) -> str:                      # pragma: no cover
        return f"<HeroImage {self.id} {self.status} {self.width}x{self.height}>"


# ===========================================================================
# V3.6 — Réseau social éducatif « Actualités »
# ---------------------------------------------------------------------------
# Le fil existant (V1) ne connaissait qu'un texte et une photo. Le fondateur a
# demandé un véritable espace communautaire : stories de 24 h, plusieurs
# médias, vidéos, documents PDF, liens, commentaires imbriqués, partages,
# signalements et modération.
#
# Rien n'a été supprimé : `Post.image_filename` reste utilisé (anciennes
# publications et fil du profil), et les nouvelles structures **s'ajoutent**.
# ===========================================================================

#: Types de publication proposés à la rédaction.
POST_KINDS = {
    "general":  {"label": "Publication", "icon": "message", "help": "Partage libre avec la communauté"},
    "pedagogie": {"label": "Pédagogie", "icon": "book", "help": "Cours, méthode, fiche de révision"},
    "annonce":  {"label": "Annonce", "icon": "megaphone", "help": "Information officielle de l'équipe"},
    "ecole":    {"label": "Vie scolaire", "icon": "calendar", "help": "Actualité de l'établissement"},
    "eleve":    {"label": "Élève", "icon": "user", "help": "Travail, question ou découverte d'élève"},
    "defi":     {"label": "Défi", "icon": "target", "help": "Défi éducatif à relever"},
}

#: Filtres du fil d'actualité (l'ordre est celui des onglets).
#: Build 1.005.2 : « Pour vous » remplace « Tout » — même clé historique
#: `tout` conservée en alias pour les liens déjà partagés.
FEED_FILTERS = {
    "pour_vous": {"label": "Pour vous", "icon": "sparkles"},
    "recent":    {"label": "Récent", "icon": "clock"},
    "populaires": {"label": "Populaires", "icon": "trophy"},
    "pedagogie": {"label": "Pédagogie", "icon": "book"},
    "annonces":  {"label": "Annonces", "icon": "megaphone"},
}

#: Anciennes clés acceptées dans les adresses déjà partagées.
FEED_ALIASES = {"tout": "pour_vous", "tous": "pour_vous", "": "pour_vous"}

#: Types de médias acceptés dans une publication.
MEDIA_KINDS = {"image", "video", "document", "link"}

#: Tailles maximales (le serveur refuse au-delà, jamais le navigateur seul).
POST_IMAGE_MAX_BYTES = 4 * 1024 * 1024          # 4 Mo par image
POST_VIDEO_MAX_BYTES = 24 * 1024 * 1024         # 24 Mo par vidéo
POST_DOC_MAX_BYTES = 10 * 1024 * 1024           # 10 Mo par document
POST_MAX_MEDIA = 6                              # 6 pièces jointes au plus
STORY_MAX_BYTES = 12 * 1024 * 1024              # 12 Mo par story
STORY_TTL_HOURS = 24                            # une story vit 24 h


class PostMedia(db.Model):
    """Une pièce jointe d'une publication : image, vidéo, document ou lien.

    Une publication peut en porter plusieurs (`position` garde l'ordre choisi
    par l'auteur). Le fichier est stocké en **base** (`data`) : il suit donc les
    sauvegardes et fonctionne à l'identique sur PythonAnywhere et sur Render,
    dont le disque est effacé à chaque déploiement.
    """

    __tablename__ = "post_media"

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    kind = db.Column(db.String(12), nullable=False, default="image", index=True)
    filename = db.Column(db.String(255), default="")
    name = db.Column(db.String(255), default="")
    mime = db.Column(db.String(120), default="")
    size = db.Column(db.Integer, default=0)
    url = db.Column(db.String(400), default="")
    data = db.Column(db.LargeBinary)
    position = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=utcnow)

    post = db.relationship("Post", backref=db.backref("media", cascade="all, delete-orphan",
                                                      order_by="PostMedia.position"))


class Story(db.Model):
    """Une story : photo ou courte vidéo, visible **24 heures**."""

    __tablename__ = "stories"

    id = db.Column(db.Integer, primary_key=True)
    author_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    kind = db.Column(db.String(12), default="image")      # image / video
    filename = db.Column(db.String(255), default="")
    name = db.Column(db.String(255), default="")
    mime = db.Column(db.String(120), default="")
    size = db.Column(db.Integer, default=0)
    data = db.Column(db.LargeBinary)
    caption = db.Column(db.String(200), default="")
    created_at = db.Column(db.DateTime, default=utcnow, index=True)
    expires_at = db.Column(db.DateTime, index=True)

    author = db.relationship("User")
    views = db.relationship("StoryView", back_populates="story", cascade="all, delete-orphan")

    def is_alive(self) -> bool:
        return bool(self.expires_at) and self.expires_at > utcnow()


class StoryView(db.Model):
    """Marque une story comme vue (cercle coloré → cercle gris)."""

    __tablename__ = "story_views"
    __table_args__ = (db.UniqueConstraint("story_id", "user_id", name="uq_story_view"),)

    id = db.Column(db.Integer, primary_key=True)
    story_id = db.Column(db.Integer, db.ForeignKey("stories.id", ondelete="CASCADE"),
                         nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    viewed_at = db.Column(db.DateTime, default=utcnow)

    story = db.relationship("Story", back_populates="views")
    user = db.relationship("User")


class StoryReply(db.Model):
    """Réponse envoyée à l'auteur d'une story (build 1.005.2).

    Comme sur les grands réseaux sociaux, la réponse part en message privé :
    l'auteur la reçoit dans sa conversation avec la personne, et une
    notification est créée. Rien n'est public.
    """

    __tablename__ = "story_replies"

    id = db.Column(db.Integer, primary_key=True)
    story_id = db.Column(db.Integer, db.ForeignKey("stories.id", ondelete="CASCADE"),
                         nullable=False, index=True)
    author_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    body = db.Column(db.String(400), nullable=False, default="")
    created_at = db.Column(db.DateTime, default=utcnow, index=True)

    story = db.relationship("Story", backref=db.backref("replies", cascade="all, delete-orphan"))
    author = db.relationship("User")


class CommentReaction(db.Model):
    """Une réaction (emoji) sur un commentaire — une seule par personne."""

    __tablename__ = "comment_reactions"
    __table_args__ = (db.UniqueConstraint("comment_id", "user_id", name="uq_comment_reaction"),)

    id = db.Column(db.Integer, primary_key=True)
    comment_id = db.Column(db.Integer, db.ForeignKey("post_comments.id", ondelete="CASCADE"),
                           nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    kind = db.Column(db.String(12), nullable=False, default="love")
    created_at = db.Column(db.DateTime, default=utcnow)

    comment = db.relationship("PostComment", backref=db.backref("reactions", cascade="all, delete-orphan"))
    user = db.relationship("User")


class PostShare(db.Model):
    """Trace d'un partage : dans le fil, vers un salon, un message ou un lien."""

    __tablename__ = "post_shares"

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    target = db.Column(db.String(16), default="fil")      # fil / salon / message / lien
    target_ref = db.Column(db.String(120), default="")    # salon ou destinataire
    note = db.Column(db.String(400), default="")
    created_at = db.Column(db.DateTime, default=utcnow, index=True)

    post = db.relationship("Post", backref=db.backref("shares", cascade="all, delete-orphan"))
    user = db.relationship("User")


class PostReport(db.Model):
    """Signalement d'une publication par un membre de la communauté."""

    __tablename__ = "post_reports"

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    reporter_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                            nullable=False, index=True)
    reason = db.Column(db.String(40), default="autre")
    details = db.Column(db.String(400), default="")
    status = db.Column(db.String(12), default="ouvert", index=True)   # ouvert / traite
    created_at = db.Column(db.DateTime, default=utcnow, index=True)
    treated_at = db.Column(db.DateTime)
    treated_by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))

    post = db.relationship("Post", backref=db.backref("reports", cascade="all, delete-orphan"))
    reporter = db.relationship("User", foreign_keys=[reporter_id])
    treated_by = db.relationship("User", foreign_keys=[treated_by_id])


class PostBlock(db.Model):
    """Suspension temporaire du droit de publier (en cas d'abus)."""

    __tablename__ = "post_blocks"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    reason = db.Column(db.String(200), default="")
    created_at = db.Column(db.DateTime, default=utcnow, index=True)
    until = db.Column(db.DateTime, index=True)
    by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    lifted_at = db.Column(db.DateTime)

    user = db.relationship("User", foreign_keys=[user_id])
    by = db.relationship("User", foreign_keys=[by_id])


# ---------------------------------------------------------------------------
# DEVOIRS (build 1.007.0)
# ---------------------------------------------------------------------------
#: Un devoir est `brouillon` tant que le professeur ne l'a pas publié ;
#: `archive` le retire des listes sans toucher aux rendus déjà notés.
STATUTS_DEVOIR = ("brouillon", "publie", "archive")

#: Extensions acceptées pour un rendu. Volontairement **plus étroit** que
#: l'ensemble général : ni SVG (peut porter du script), ni HTML. Les fichiers
#: sont toujours servis en pièce jointe, jamais interprétés.
EXTENSIONS_RENDU = {"pdf", "doc", "docx", "odt", "rtf", "txt", "md",
                    "png", "jpg", "jpeg", "webp", "zip"}

#: Taille maximale d'un rendu (12 Mo).
TAILLE_MAX_RENDU = 12 * 1024 * 1024


class Assignment(db.Model):
    """Devoir publié par un professeur sur l'un de ses cours."""

    __tablename__ = "assignments"
    __table_args__ = (
        db.Index("ix_assignments_module_statut", "module_id", "status"),
    )

    id = db.Column(db.Integer, primary_key=True)
    module_id = db.Column(db.Integer, db.ForeignKey("modules.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id", ondelete="SET NULL"), index=True)
    created_by = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), index=True)

    title = db.Column(db.String(190), nullable=False)
    instructions = db.Column(db.Text, default="")
    due_at = db.Column(db.DateTime, index=True)        # None = pas d'échéance
    max_score = db.Column(db.Integer, default=20)
    allow_late = db.Column(db.Boolean, default=False)  # rendu tardif accepté ?
    require_file = db.Column(db.Boolean, default=False)

    status = db.Column(db.String(12), default="brouillon", index=True)
    published_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    module = db.relationship("Module")
    subject = db.relationship("Subject")
    author = db.relationship("User", foreign_keys=[created_by])
    submissions = db.relationship(
        "AssignmentSubmission", back_populates="assignment",
        cascade="all, delete-orphan", order_by="AssignmentSubmission.submitted_at",
    )

    @property
    def est_publie(self) -> bool:
        return self.status == "publie"

    @property
    def est_archive(self) -> bool:
        return self.status == "archive"

    def echeance_depassee(self, maintenant=None) -> bool:
        if not self.due_at:
            return False
        return (maintenant or utcnow()) > self.due_at

    def rendu_de(self, user_id: int):
        """Le rendu de cet élève, s'il existe (un seul par élève)."""
        for rendu in self.submissions:
            if rendu.user_id == user_id:
                return rendu
        return None

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Assignment {self.id} {self.title[:30]!r}>"


class AssignmentSubmission(db.Model):
    """Travail rendu par un élève.

    Une seule ligne par couple (devoir, élève) : re-rendre met à jour la même
    ligne tant que l'échéance le permet — c'est ce qui interdit les doublons.
    """

    __tablename__ = "assignment_submissions"
    __table_args__ = (
        db.UniqueConstraint("assignment_id", "user_id", name="uq_rendu_devoir_eleve"),
    )

    id = db.Column(db.Integer, primary_key=True)
    assignment_id = db.Column(db.Integer, db.ForeignKey("assignments.id", ondelete="CASCADE"),
                              nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)

    body = db.Column(db.Text, default="")
    file_stored = db.Column(db.String(120))
    file_name = db.Column(db.String(255))
    file_size = db.Column(db.Integer, default=0)

    submitted_at = db.Column(db.DateTime, default=utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)
    late = db.Column(db.Boolean, default=False)

    score = db.Column(db.Float)                        # None = non noté
    feedback = db.Column(db.Text, default="")
    graded_at = db.Column(db.DateTime)
    graded_by = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))

    assignment = db.relationship("Assignment", back_populates="submissions")
    student = db.relationship("User", foreign_keys=[user_id])
    grader = db.relationship("User", foreign_keys=[graded_by])

    @property
    def est_note(self) -> bool:
        return self.graded_at is not None and self.score is not None

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Rendu devoir={self.assignment_id} eleve={self.user_id}>"


# ---------------------------------------------------------------------------
# BIBLIOTHÈQUE NUMÉRIQUE (build 1.009.0)
# ---------------------------------------------------------------------------
#: Types de ressources proposés. « lien » ne stocke aucun fichier : il pointe
#: vers une adresse externe vérifiée (http/https uniquement).
TYPES_RESSOURCE = {
    "pdf": {"label": "Document PDF", "icone": "file"},
    "document": {"label": "Fiche / document", "icone": "book-open"},
    "image": {"label": "Image", "icone": "file"},
    "video": {"label": "Vidéo", "icone": "video"},
    "audio": {"label": "Audio", "icone": "play"},
    "lien": {"label": "Lien externe", "icone": "link"},
}

#: Extensions acceptées dans la bibliothèque. Pas de SVG ni de HTML : ces
#: formats peuvent porter du script, et une bibliothèque est publique aux
#: élèves. Les fichiers sont toujours servis en pièce jointe.
EXTENSIONS_BIBLIOTHEQUE = {
    "pdf", "doc", "docx", "odt", "rtf", "txt", "md", "epub", "csv",
    "ppt", "pptx", "xls", "xlsx", "zip",
    "png", "jpg", "jpeg", "webp", "gif",
    "mp4", "webm", "mp3", "ogg", "wav",
}

#: Taille maximale d'un fichier de bibliothèque (25 Mo).
TAILLE_MAX_BIBLIOTHEQUE = 25 * 1024 * 1024


class LibraryItem(db.Model):
    """Ressource de la bibliothèque : un fichier déposé **ou** un lien.

    Cycle de vie : ``publie`` (visible par tous les élèves) ou ``brouillon``
    (visible seulement de son auteur et du fondateur). Archiver revient à
    dépublier : la fiche et le fichier restent, rien n'est perdu.
    """

    __tablename__ = "library_items"
    __table_args__ = (
        db.Index("ix_library_statut_matiere", "status", "subject_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(190), nullable=False)
    summary = db.Column(db.Text, default="")
    kind = db.Column(db.String(16), nullable=False, default="pdf", index=True)

    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id", ondelete="SET NULL"), index=True)
    module_id = db.Column(db.Integer, db.ForeignKey("modules.id", ondelete="SET NULL"), index=True)
    #: Niveau scolaire visé, vide = tous les niveaux.
    level = db.Column(db.String(32), default="", index=True)
    tags = db.Column(db.String(190), default="")

    #: Adresse externe (type « lien »), toujours http/https.
    url = db.Column(db.String(500), default="")

    file_stored = db.Column(db.String(120))
    file_name = db.Column(db.String(255), default="")
    file_size = db.Column(db.Integer, default=0)
    mime = db.Column(db.String(100), default="")

    status = db.Column(db.String(12), default="publie", index=True)
    downloads = db.Column(db.Integer, default=0, nullable=False)

    created_by = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), index=True)
    created_at = db.Column(db.DateTime, default=utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    subject = db.relationship("Subject")
    module = db.relationship("Module")
    author = db.relationship("User", foreign_keys=[created_by])

    @property
    def est_publie(self) -> bool:
        return self.status == "publie"

    @property
    def a_un_fichier(self) -> bool:
        return bool(self.file_stored)

    @property
    def extension(self) -> str:
        if self.file_name and "." in self.file_name:
            return self.file_name.rsplit(".", 1)[-1].lower()
        return ""

    @property
    def libelle_type(self) -> str:
        return TYPES_RESSOURCE.get(self.kind, TYPES_RESSOURCE["document"])["label"]

    def __repr__(self) -> str:  # pragma: no cover
        return f"<LibraryItem {self.id} {self.title[:30]!r}>"


# ---------------------------------------------------------------------------
# EMPLOI DU TEMPS (build 1.009.0)
# ---------------------------------------------------------------------------
#: Jours de la semaine, indexés de 0 (lundi) à 6 (dimanche) comme `date.weekday`.
JOURS_SEMAINE = ("Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche")


class ScheduleSlot(db.Model):
    """Un créneau de cours : un jour, une heure de début et de fin.

    Les minutes sont stockées en entier depuis minuit (``start_min``,
    ``end_min``) : les comparaisons de chevauchement sont exactes et le fuseau
    horaire reste celui de l'établissement, sans conversion implicite.
    """

    __tablename__ = "schedule_slots"
    __table_args__ = (
        db.Index("ix_schedule_jour_niveau", "weekday", "level"),
        db.UniqueConstraint("module_id", "weekday", "start_min", "level",
                            name="uq_creneau_module_jour_heure"),
    )

    id = db.Column(db.Integer, primary_key=True)
    module_id = db.Column(db.Integer, db.ForeignKey("modules.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id", ondelete="SET NULL"), index=True)
    level = db.Column(db.String(32), default="", index=True)
    weekday = db.Column(db.Integer, nullable=False, index=True)   # 0 = lundi
    start_min = db.Column(db.Integer, nullable=False)             # minutes depuis minuit
    end_min = db.Column(db.Integer, nullable=False)
    room = db.Column(db.String(60), default="")
    note = db.Column(db.String(190), default="")

    created_by = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    created_at = db.Column(db.DateTime, default=utcnow)

    module = db.relationship("Module")
    subject = db.relationship("Subject")
    author = db.relationship("User", foreign_keys=[created_by])

    @property
    def jour_libelle(self) -> str:
        return JOURS_SEMAINE[self.weekday] if 0 <= self.weekday <= 6 else ""

    @property
    def debut(self) -> str:
        return f"{self.start_min // 60:02d}h{self.start_min % 60:02d}"

    @property
    def fin(self) -> str:
        return f"{self.end_min // 60:02d}h{self.end_min % 60:02d}"

    @property
    def plage(self) -> str:
        return f"{self.debut} – {self.fin}"

    @property
    def duree_minutes(self) -> int:
        return max(0, self.end_min - self.start_min)

    def chevauche(self, jour: int, debut: int, fin: int, niveau: str) -> bool:
        """Vrai si le créneau occupe déjà ce jour et cette plage pour ce niveau."""
        if jour != self.weekday or (niveau or "") != (self.level or ""):
            return False
        return debut < self.end_min and self.start_min < fin

    def __repr__(self) -> str:  # pragma: no cover
        return f"<ScheduleSlot {self.jour_libelle} {self.plage}>"


# ===========================================================================
# Build 1.038.0 — MODULE « ALLER EN ALLEMAGNE » 🇩🇪
# ---------------------------------------------------------------------------
# Quatre tables, toutes nouvelles : aucun champ existant n'est modifié.
#   DeutschProfil  : le suivi d'une personne (niveau, XP, série de jours)
#   DeutschLecon   : une leçon terminée (et son meilleur score de quiz)
#   DeutschMot     : un mot appris (vocabulaire + flashcards)
#   DeutschFavori  : une phrase mise de côté
# ===========================================================================
class DeutschProfil(db.Model):
    """Progression d'une personne dans le parcours allemand.

    Une seule ligne par compte, créée à la première visite. Le niveau est
    recalculé par le service à partir des leçons terminées : il n'est jamais
    choisi à la main.
    """

    __tablename__ = "deutsch_profils"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, unique=True, index=True)
    xp = db.Column(db.Integer, default=0, nullable=False)
    serie_jours = db.Column(db.Integer, default=0, nullable=False)   # jours consécutifs
    meilleure_serie = db.Column(db.Integer, default=0, nullable=False)
    dernier_jour = db.Column(db.String(10), default="")              # « 2026-11-16 » (UTC)
    cree_le = db.Column(db.DateTime, default=utcnow)
    maj_le = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    user = db.relationship("User")

    @classmethod
    def de(cls, user_id: int):
        """La fiche de cette personne (créée si absente)."""
        fiche = cls.query.filter_by(user_id=user_id).first()
        if fiche is None:
            fiche = cls(user_id=user_id)
            db.session.add(fiche)
            try:
                db.session.commit()
            except Exception:      # deux onglets ouverts en même temps
                db.session.rollback()
                fiche = cls.query.filter_by(user_id=user_id).first()
        return fiche


class DeutschLecon(db.Model):
    """Une leçon terminée par une personne, avec son meilleur score."""

    __tablename__ = "deutsch_lecons"
    __table_args__ = (db.UniqueConstraint("user_id", "lecon", name="uq_deutsch_lecon"),)

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    lecon = db.Column(db.String(80), nullable=False, index=True)     # ex. « a1-03 »
    score = db.Column(db.Integer, default=0, nullable=False)          # % du quiz
    termine_le = db.Column(db.DateTime, default=utcnow)

    user = db.relationship("User")


class DeutschMot(db.Model):
    """Un mot du vocabulaire appris (ou à réviser)."""

    __tablename__ = "deutsch_mots"
    __table_args__ = (db.UniqueConstraint("user_id", "mot", name="uq_deutsch_mot"),)

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    mot = db.Column(db.String(120), nullable=False)      # le mot allemand
    reussites = db.Column(db.Integer, default=0, nullable=False)
    vu_le = db.Column(db.DateTime, default=utcnow)

    user = db.relationship("User")


class DeutschFavori(db.Model):
    """Une phrase de la bibliothèque mise de côté."""

    __tablename__ = "deutsch_favoris"
    __table_args__ = (db.UniqueConstraint("user_id", "phrase", name="uq_deutsch_favori"),)

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    phrase = db.Column(db.String(80), nullable=False)     # identifiant de la phrase
    cree_le = db.Column(db.DateTime, default=utcnow)

    user = db.relationship("User")


class DeutschPermission(db.Model):
    """Build 1.040.0 — autorisation exceptionnelle accordée par la Super Admin.

    Un étudiant Deutsch ne voit que son niveau principal. Pour ouvrir un peu
    plus, la Super Admin pose une ligne ici :

    * `kind="niveau"` + `target="A2"` : tout un niveau en plus ;
    * `kind="lecon"` + `target="a2-03"` : un seul chapitre.

    Rien n'est jamais effacé : retirer une autorisation pose `revoked_at`.
    L'historique dit **qui** a accordé, **quand**, et **qui** a retiré.
    """

    __tablename__ = "deutsch_permissions"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    kind = db.Column(db.String(10), nullable=False, default="niveau")   # niveau / lecon
    target = db.Column(db.String(20), nullable=False)                   # "A2" ou "a2-03"
    note = db.Column(db.String(200), default="")
    granted_by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    created_at = db.Column(db.DateTime, nullable=False, default=utcnow)
    revoked_at = db.Column(db.DateTime)
    revoked_by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))

    user = db.relationship("User", foreign_keys=[user_id])
    granted_by = db.relationship("User", foreign_keys=[granted_by_id])
    revoked_by = db.relationship("User", foreign_keys=[revoked_by_id])

    @property
    def est_active(self) -> bool:
        return self.revoked_at is None

    @property
    def libelle(self) -> str:
        if self.kind == "lecon":
            from . import deutsch
            contenu = deutsch.par_cle(self.target or "")
            if contenu:
                return contenu["titre"]
        return NIVEAUX_DEUTSCH_LABELS.get(self.target or "", self.target or "")


class AupairQuestion(db.Model):
    """Build 1.041.6 — une question posée à l'assistante virtuelle.

    On enregistre la question, la réponse renvoyée (parmi les fiches
    vérifiées) et si l'assistante a su répondre. Deux usages, tous les deux
    utiles au fondateur :

    1. **améliorer les fiches** : les questions sans réponse montrent ce qui
       manque à la base de connaissances ;
    2. **répondre aux élèves** : la page d'administration liste les questions
       restées sans réponse, pour les traiter une par une.

    Aucune donnée sensible : ni mot de passe, ni e-mail, seulement la question.
    """

    __tablename__ = "aupair_questions"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"),
                        nullable=True, index=True)
    question = db.Column(db.String(400), nullable=False)
    fiches = db.Column(db.String(200), nullable=False, default="")   # clés séparées par virgule
    repondu = db.Column(db.Boolean, nullable=False, default=True, index=True)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False, index=True)

    user = db.relationship("User")

    def __repr__(self) -> str:                                    # pragma: no cover
        return f"<AupairQuestion {self.id} {'ok' if self.repondu else 'sans réponse'}>"


class DemandeInscription(db.Model):
    """Build 1.042.0 — demande de compte « Aller en Allemagne ».

    Pourquoi une **demande** et non un compte immédiat : la plateforme n'a pas
    d'inscription libre (règle du fondateur : les comptes sont créés par
    l'établissement). Une page publique qui créerait un compte toute seule
    ouvrirait l'intranet scolaire à n'importe qui.

    Ici, la personne remplit un dossier complet ; **rien n'entre dans
    `users`**. L'administration lit le dossier, vérifie, puis approuve : c'est
    à ce moment-là qu'un compte `deutsch` est créé, avec un mot de passe
    temporaire que la personne devra changer.

    Toutes les réponses sont des champs texte : aucune donnée n'est déduite ni
    inventée. Les champs marqués `NOT NULL` sont ceux sans lesquels un dossier
    n'est pas exploitable (on ne peut pas écrire à quelqu'un sans contact).
    """

    __tablename__ = "demandes_inscription"

    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(20), unique=True, nullable=False, index=True)

    # --- identité -------------------------------------------------------
    # Build 1.042.3 — le fondateur a demandé de **séparer le nom et le prénom**
    # et d'ajouter un **pseudo** : « Le pseudo sera son login ». Les deux
    # colonnes vivent à côté de `nom_complet`, qui reste rempli (nom + prénom)
    # pour tout ce qui l'affichait déjà — rien ne casse.
    #
    # Vide pour les dossiers déposés avant ce build : l'administration les
    # complète en les approuvant (`nom_affichage` retombe alors sur
    # `nom_complet`, donc aucun dossier n'est bloqué).
    prenom = db.Column(db.String(80), nullable=False, default="")
    nom = db.Column(db.String(80), nullable=False, default="")
    #: Le pseudo **est** l'identifiant de connexion retenu pour le compte.
    #: Chaîne vide pour les dossiers antérieurs (identifiant déduit de l'e-mail).
    pseudo = db.Column(db.String(32), nullable=False, default="")
    nom_complet = db.Column(db.String(160), nullable=False)
    email = db.Column(db.String(190), nullable=False, index=True)
    telephone = db.Column(db.String(40), nullable=False, default="")
    ville = db.Column(db.String(80), nullable=False, default="")
    pays = db.Column(db.String(80), nullable=False, default="Madagascar")
    date_naissance = db.Column(db.Date, nullable=True)
    genre = db.Column(db.String(20), nullable=False, default="")

    # --- projet Allemagne ----------------------------------------------
    niveau_allemand = db.Column(db.String(10), nullable=False, default="")
    niveau_etudes = db.Column(db.String(80), nullable=False, default="")
    experience = db.Column(db.String(40), nullable=False, default="")
    objectif = db.Column(db.String(40), nullable=False, default="aupair")
    date_depart = db.Column(db.String(20), nullable=False, default="")
    duree_souhaitee = db.Column(db.String(20), nullable=False, default="")
    deja_engage = db.Column(db.Boolean, nullable=False, default=False)
    famille_trouvee = db.Column(db.Boolean, nullable=False, default=False)

    # --- langues et compétences ----------------------------------------
    langues = db.Column(db.String(255), nullable=False, default="")
    permis = db.Column(db.Boolean, nullable=False, default=False)
    diplome = db.Column(db.String(160), nullable=False, default="")

    # --- disponibilité et motivation ------------------------------------
    disponibilite = db.Column(db.String(80), nullable=False, default="")
    motivation = db.Column(db.Text, nullable=False, default="")
    comment_nous_avez_connus = db.Column(db.String(80), nullable=False, default="")
    accepte_reglement = db.Column(db.Boolean, nullable=False, default=False)

    # --- suivi (administration) ------------------------------------------
    statut = db.Column(db.String(20), nullable=False, default="en_attente", index=True)
    note_admin = db.Column(db.String(400), nullable=False, default="")
    decide_le = db.Column(db.DateTime, nullable=True)
    decide_par = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"),
                           nullable=True)
    compte_cree_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"),
                               nullable=True)
    cree_le = db.Column(db.DateTime, nullable=False, default=utcnow, index=True)
    ip_depose = db.Column(db.String(60), nullable=False, default="")

    # Build 1.042.2 — la personne choisit elle-même son mot de passe **au moment
    # de l'inscription** : c'est celui-là qui lui servira à se connecter dès que
    # son dossier est accepté. Il est haché (jamais lisible, jamais renvoyé) et
    # rend inutile le mot de passe temporaire que l'administration devait
    # transmettre à la main.
    # NULL pour les dossiers déposés avant ce build : ils gardent le
    # fonctionnement précédent (mot de passe temporaire), rien n'est perdu.
    mot_de_passe_hash = db.Column(db.String(255), nullable=True)
    #: L'identifiant que la personne est invitée à retenir (dérivé de son
    #: e-mail, unicité vérifiée). Affiché à la confirmation et dans le suivi.
    identifiant_souhaite = db.Column(db.String(32), nullable=False, default="")

    decide_par_user = db.relationship("User", foreign_keys=[decide_par])
    compte = db.relationship("User", foreign_keys=[compte_cree_id])

    #: Statuts possibles, dans l'ordre du parcours.
    STATUTS = ("en_attente", "approuvee", "refusee", "annulee")

    @property
    def nom_affichage(self) -> str:
        """Le nom à montrer : « Prénom Nom » quand les deux sont saisis, sinon
        l'ancien `nom_complet` (dossiers déposés avant le build 1.042.3)."""
        morceaux = [(self.prenom or "").strip(), (self.nom or "").strip()]
        compose = " ".join(m for m in morceaux if m)
        return compose or (self.nom_complet or "").strip()

    @property
    def identite_complete(self) -> bool:
        """Vrai quand prénom, nom et pseudo sont tous renseignés. Un dossier
        incomplet (déposé avant la 1.042.3) ne peut pas être approuvé tel quel :
        l'administration complète d'abord."""
        return bool((self.prenom or "").strip() and (self.nom or "").strip()
                    and (self.pseudo or "").strip())

    @property
    def statut_label(self) -> str:
        return {"en_attente": "En attente", "approuvee": "Approuvée",
                "refusee": "Refusée", "annulee": "Annulée"}.get(self.statut, self.statut)

    @property
    def age(self) -> int | None:
        """L'âge en années révolues, à partir de la date de naissance saisie."""
        if not self.date_naissance:
            return None
        aujourdhui = utcnow().date()
        return (aujourdhui - self.date_naissance).days // 365

    @property
    def email_valide(self) -> bool:
        return bool(EMAIL_SIMPLE.match(self.email or ""))

    #: Libellés lisibles des choix — utilisés par la page de suivi et par
    #: l'administration. La table `app.inscriptions.CHAMPS` reste la source du
    #: formulaire ; ce sont ici les mêmes textes, figés pour l'historique : un
    #: libellé qui change demain ne doit pas réécrire un dossier d'hier.
    OBJECTIFS = {
        "aupair": "Au Pair (garde d'enfants dans une famille)",
        "ausbildung": "Ausbildung (formation en alternance)",
        "travail": "Travailler (Chancenkarte)",
        "etudes": "Étudier",
        "indecis": "Je souhaite être conseillé(e)",
    }
    DEPARTS = {
        "-6": "Dans moins de 6 mois", "6-12": "Dans 6 à 12 mois",
        "12-18": "Dans 12 à 18 mois", "plus": "Dans plus de 18 mois",
        "inconnu": "Pas encore fixé",
    }

    @property
    def objectif_label(self) -> str:
        return self.OBJECTIFS.get(self.objectif or "", self.objectif or "—")

    @property
    def date_depart_label(self) -> str:
        return self.DEPARTS.get(self.date_depart or "", self.date_depart or "Pas encore fixé")

    def __repr__(self) -> str:                                    # pragma: no cover
        return f"<DemandeInscription {self.reference} {self.statut}>"


# ---------------------------------------------------------------------------
# Build 1.043.0 — le programme d'allemand B1 apporte ses propres tables.
# L'import en fin de fichier les inscrit dans les métadonnées du `db` : ainsi
# `db.create_all()` les crée sans migration, et aucun modèle existant ne
# change. Les six tables sont préfixées `b1_` : aucun risque de collision.
# ---------------------------------------------------------------------------
from . import b1_models  # noqa: E402,F401  (import pour effet de bord)

# ---------------------------------------------------------------------------
# Build 1.056.0 — PARCOURS D'ALLEMAND A1 (12 chapitres + 4 plateformes).
# Même principe que pour le B1 : les tables sont préfixées `a1_`, l'import en
# fin de fichier les inscrit dans les métadonnées de `db` sans toucher à aucun
# modèle existant. Aucun compte, aucune progression n'est concerné.
# ---------------------------------------------------------------------------
from . import a1_models  # noqa: E402,F401  (import pour effet de bord)

# ---------------------------------------------------------------------------
# Build 1.062.0 — PARCOURS D'ALLEMAND A2.1 (14 unités + 4 stations).
# Même principe que pour le A1 et le B1 : les tables sont préfixées `a2_`, et
# l'import en fin de fichier les inscrit dans les métadonnées de `db`. Sans
# cette ligne, `create_all()` — appelé par `ensure_schema()` pendant
# `create_app()` — ignorerait les neuf tables `a2_*` : le chargeur échouerait
# silencieusement au démarrage et le parcours resterait vide. Aucun modèle
# existant ne change, aucune donnée n'est touchée.
# ---------------------------------------------------------------------------
from . import a2_models  # noqa: E402,F401  (import pour effet de bord)
