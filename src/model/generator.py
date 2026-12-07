import secrets
import string

MIN_PASSWORD_LENGTH = 4
MAX_PASSWORD_LENGTH = 128
DEFAULT_PASSWORD_LENGTH = 16

LOWERCASE_CHARACTERS = string.ascii_lowercase
UPPERCASE_CHARACTERS = string.ascii_uppercase
DIGIT_CHARACTERS = string.digits
SYMBOL_CHARACTERS = "!@#$%^&*()-_=+[]{};:,.?/"


def generate_password(
    length: int,
    *,
    use_lowercase: bool = True,
    use_uppercase: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str:
    """Génère un mot de passe aléatoire respectant les catégories demandées.

    Chaque catégorie sélectionnée est représentée au moins une fois dans le
    résultat, ce qui garantit que le mot de passe utilise bien tous les types de
    caractères choisis par l'utilisateur.
    """
    if not MIN_PASSWORD_LENGTH <= length <= MAX_PASSWORD_LENGTH:
        raise ValueError(
            f"La longueur doit être comprise entre {MIN_PASSWORD_LENGTH} et "
            f"{MAX_PASSWORD_LENGTH} caractères."
        )

    pools = []
    if use_lowercase:
        pools.append(LOWERCASE_CHARACTERS)
    if use_uppercase:
        pools.append(UPPERCASE_CHARACTERS)
    if use_digits:
        pools.append(DIGIT_CHARACTERS)
    if use_symbols:
        pools.append(SYMBOL_CHARACTERS)

    if not pools:
        raise ValueError("Sélectionnez au moins un type de caractères.")

    if length < len(pools):
        raise ValueError(
            "La longueur est trop courte pour intégrer toutes les catégories "
            "sélectionnées.",
        )

    # Un caractère garanti par catégorie...
    characters = [secrets.choice(pool) for pool in pools]

    # ... puis le reste du mot de passe dans l'ensemble des caractères autorisés.
    allowed_characters = "".join(pools)
    characters.extend(
        secrets.choice(allowed_characters) for _ in range(length - len(pools))
    )

    # On mélange pour ne pas toujours placer les caractères garantis au début.
    secrets.SystemRandom().shuffle(characters)
    return "".join(characters)
