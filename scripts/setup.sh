#!/usr/bin/env bash
# =============================================================================
# setup.sh — Installation complète du pipeline de thèse sur un nouveau poste
# =============================================================================
# Appelé par : make install
# Idempotent : peut être relancé sans risque.
#
# Étapes :
#   1. Vérifier Python 3 et pip
#   2. Installer les paquets Python depuis requirements.txt
#   3. Configurer le hook Git (core.hooksPath = scripts/git-hooks)
#   4. Ajouter l'alias 'doctor' à ~/.bashrc (si pas déjà présent)
#   5. Lancer doctor pour valider l'installation
# =============================================================================
set -euo pipefail

cd "$(dirname "$0")/.."
ROOT="$(pwd)"

# Couleurs
if [ -t 1 ]; then
    GREEN="\033[32m"
    YELLOW="\033[33m"
    BLUE="\033[34m"
    BOLD="\033[1m"
    RESET="\033[0m"
else
    GREEN=""; YELLOW=""; BLUE=""; BOLD=""; RESET=""
fi

step() {
    echo ""
    echo -e "${BOLD}${BLUE}── $1${RESET}"
}

ok() {
    echo -e "  ${GREEN}✓${RESET} $1"
}

warn() {
    echo -e "  ${YELLOW}⚠${RESET} $1"
}

# -----------------------------------------------------------------------------
# 1. Python + pip
# -----------------------------------------------------------------------------
step "Vérification de Python 3 et pip"

if ! command -v python3 >/dev/null 2>&1; then
    echo "  ✗ python3 absent. Installer avec : sudo apt install python3 python3-pip"
    exit 1
fi
ok "python3 : $(python3 --version)"

if ! python3 -m pip --version >/dev/null 2>&1; then
    warn "pip absent. Installation : sudo apt install python3-pip"
    exit 1
fi
ok "pip : $(python3 -m pip --version | awk '{print $1, $2}')"

# -----------------------------------------------------------------------------
# 2. Paquets Python
# -----------------------------------------------------------------------------
step "Installation des paquets Python"

if [ -f requirements.txt ]; then
    python3 -m pip install --user --upgrade --quiet -r requirements.txt
    ok "Paquets installés depuis requirements.txt"
else
    warn "requirements.txt absent — étape sautée"
fi

# -----------------------------------------------------------------------------
# 3. Hook Git
# -----------------------------------------------------------------------------
step "Activation du hook pre-commit (audit anti-IA)"

if [ -d .git ]; then
    CURRENT=$(git config --get core.hooksPath 2>/dev/null || echo "")
    if [ "$CURRENT" = "scripts/git-hooks" ]; then
        ok "core.hooksPath déjà configuré"
    else
        git config core.hooksPath scripts/git-hooks
        ok "core.hooksPath = scripts/git-hooks"
    fi
    if [ -f scripts/git-hooks/pre-commit ] && [ ! -x scripts/git-hooks/pre-commit ]; then
        chmod +x scripts/git-hooks/pre-commit
        ok "scripts/git-hooks/pre-commit rendu exécutable"
    fi
else
    warn "Pas un dépôt Git — hook non configuré"
fi

# -----------------------------------------------------------------------------
# 4. Alias 'doctor' dans ~/.bashrc
# -----------------------------------------------------------------------------
step "Configuration de l'alias 'doctor'"

ALIAS_LINE="alias doctor='python3 ${ROOT}/scripts/doctor.py'"
BASHRC="${HOME}/.bashrc"

if [ -f "$BASHRC" ]; then
    if grep -qxF "$ALIAS_LINE" "$BASHRC"; then
        ok "Alias 'doctor' déjà présent dans ~/.bashrc"
    else
        # Supprimer une ancienne version pointant vers un autre chemin
        if grep -q "alias doctor=" "$BASHRC"; then
            sed -i '/alias doctor=/d' "$BASHRC"
            ok "Ancien alias 'doctor' supprimé"
        fi
        {
            echo ""
            echo "# Thèse — pipeline (ajouté par scripts/setup.sh)"
            echo "$ALIAS_LINE"
        } >> "$BASHRC"
        ok "Alias 'doctor' ajouté à ~/.bashrc"
        warn "Lancer : source ~/.bashrc  (ou ouvrir un nouveau terminal)"
    fi
else
    warn "~/.bashrc absent — alias non ajouté"
fi

# -----------------------------------------------------------------------------
# 5. Diagnostic final
# -----------------------------------------------------------------------------
step "Diagnostic de l'installation"

python3 scripts/doctor.py
