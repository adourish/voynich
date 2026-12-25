"""Follow-up 6, idea 1: Latin shortened the way medieval scribes did it.

    from ideas_latin import shorten
    words = shorten(latin_words, "light", seed=1)        # a list of words; extra signs are single characters

The rules are the common ones in handbooks of medieval Latin abbreviation (the best known is Cappelli's
dictionary). They are written here from general knowledge of those handbooks; no handbook was opened for
this, and no real abbreviated manuscript was copied. Real scribes varied a lot more than this.

The extra signs (one character each, none of them a letter of the plain text):
  9   the "9" sign: -us at the end of a word, con- or com- at the start (one shape for both, as in real hands)
  4   the "rum" sign: -rum at the end of a word
  ~   a stroke over the letter before it: an m or n has been left out
  ;   the small "3" or semicolon sign: -que (written q;) and -bus (written b;)
  P   p with a stroke through its tail: per, par, por
  R   p with a curl: pro
  B   p with a stroke above: prae, pre
  2   the "2" sign: -ur at the end of a word
  '   a hook above: er or re left out; also the general "something is missing here" mark
  7   the Tironian sign for the word et
  E   the sign for the word est

Three strengths. Each builds on the one before.
  light   -us, -rum, -que, final m, con-/com-, per/par/por, pro, prae/pre, m or n dropped before a consonant
  medium  light + et, est, non, the qu- words, -ur, -bus, er/re left out
  heavy   medium + about fifty very common words cut to two or three letters, ae written e,
          and any word still longer than six signs cut to its first three signs, a mark and its last sign

A scribe does not shorten every time. Each time a rule could be used it is used with chance KEEP (0.9).
"""
import random
import re

KEEP = 0.9
STRENGTHS = ["plain", "light", "medium", "heavy"]
VOWELS = "aeiouy"

SHORT_WORDS = {
    "dominus": "dn9", "domini": "dni", "domino": "dno", "dominum": "dnm", "domine": "dne",
    "deus": "ds", "dei": "di", "deo": "do", "deum": "dm",
    "sanctus": "scs", "sancti": "sci", "sancta": "sca", "sanctum": "scm", "sanctae": "sce",
    "omnes": "oes", "omnia": "oia", "omnis": "ois", "omnibus": "oib;", "omnium": "oiu~",
    "noster": "nr", "nostra": "nra", "nostri": "nri", "nostrum": "nrm", "nostris": "nris",
    "autem": "au~", "enim": "en", "ergo": "g'", "igitur": "gi", "sunt": "st", "esse": "ee",
    "sicut": "sic", "secundum": "scdm", "quoniam": "qm", "quia": "qa", "vero": "vo", "vel": "vl",
    "sed": "s;", "tamen": "tn", "tunc": "tc", "nunc": "nc", "hoc": "h", "haec": "hc",
    "nobis": "nob", "vobis": "vob", "ecclesia": "eccla", "ecclesiae": "eccle", "gratia": "gra",
    "frater": "fr", "fratres": "frs", "inter": "int'", "super": "sup", "propter": "ppt",
    "habet": "ht", "erat": "eat", "fuit": "ft", "etiam": "7ia~", "ibi": "i'", "ubi": "u'",
}
MEDIUM_WORDS = {"et": "7", "est": "E", "non": "n~", "quod": "qd", "quam": "qa~", "qui": "qi", "quae": "qe",
                "quo": "qo", "quem": "qe~", "quia": "qia", "quid": "qid"}


def _sub(pattern, new, word, rng, count=0):
    """Replace, but each time only with chance KEEP."""
    return re.sub(pattern, lambda mo: mo.expand(new) if rng.random() < KEEP else mo.group(0), word, count=count)


def light(word, rng):
    if len(word) > 4:
        word = _sub(r"^co[nm](?=[^aeiouy])", "9", word, rng)
    word = _sub(r"p[ae]r|por", "P", word, rng)
    word = _sub(r"pro", "R", word, rng)
    word = _sub(r"prae|pre", "B", word, rng)
    if len(word) > 3:
        word = _sub(r"(?<=[aeiou])rum$", "4", word, rng)
        word = _sub(r"us$", "9", word, rng)
        word = _sub(r"que$", "q;", word, rng)
    word = _sub(r"(?<=[aeiouy])m$", "~", word, rng)
    word = _sub(r"(?<=[aeiouy])[mn](?=[^aeiouy~9;42'])", "~", word, rng)
    return word


def medium(word, rng):
    if word in MEDIUM_WORDS and rng.random() < KEEP:
        return MEDIUM_WORDS[word]
    word = light(word, rng)
    if len(word) > 3:
        word = _sub(r"ur$", "2", word, rng)
        word = _sub(r"bus$", "b;", word, rng)
        word = _sub(r"b9$", "b;", word, rng)          # -bus already turned into b9 by the light rules
    word = _sub(r"(?<=[^aeiouy~'9PRB7E])(er|re)", "'", word, rng)
    return word


def heavy(word, rng):
    if word in SHORT_WORDS and rng.random() < KEEP:
        return SHORT_WORDS[word]
    word = word.replace("ae", "e").replace("oe", "e")
    word = medium(word, rng)
    if len(word) > 6 and rng.random() < KEEP:
        word = word[:3] + "'" + word[-1]
    return word


RULES = {"plain": lambda w, rng: w, "light": light, "medium": medium, "heavy": heavy}


def shorten(words, strength, seed):
    rng = random.Random(f"shorten|{strength}|{seed}")
    rule = RULES[strength]
    return [rule(w, rng) for w in words]
