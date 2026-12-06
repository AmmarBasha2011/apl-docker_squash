"""مولّد تلقائياً — مكتبة docker_squash لـ APL.

مكتبة docker_squash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docker_squash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCKER_SQUASH_FUNCS = {
    "دوكير_سكواش_سكواش_سكواش": "docker_squash.squash.Squash",
    "دوكير_سكواش_سكواش_سكواش_سكواش": "docker_squash.squash.Squash.squash",
    "دوكير_سكواش_سكواش_سكواش_شغّل": "docker_squash.squash.Squash.run",
    "دوكير_سكواش_ف_1_يماج_V_1_يماج": "docker_squash.v1_image.V1Image",
    "دوكير_سكواش_ف_2_يماج_V_2_يماج": "docker_squash.v2_image.V2Image",
    "دوكير_سكواش_كلي_CLI": "docker_squash.cli.CLI",
    "دوكير_سكواش_كلي_CLI_شغّل": "docker_squash.cli.CLI.run",
    "دوكير_سكواش_كلي_سينجل_ليفيل_صفّي": "docker_squash.cli.SingleLevelFilter",
    "دوكير_سكواش_كلي_سينجل_ليفيل_صفّي_صفّي": "docker_squash.cli.SingleLevelFilter.filter",
    "دوكير_سكواش_كلي_شغّل": "docker_squash.cli.run",
    "دوكير_سكواش_كلي_مي_بارسير": "docker_squash.cli.MyParser",
    "دوكير_سكواش_كلي_مي_بارسير_خطأ": "docker_squash.cli.MyParser.error",
    "دوكير_سكواش_كلي_مي_بارسير_نص_2_منطقي": "docker_squash.cli.MyParser.str2bool",
    "دوكير_سكواش_ليب_كومون_دوكير_كلينت": "docker_squash.lib.common.docker_client",
    "دوكير_سكواش_ليب_كومون_فاليد_دوكير_كونيكتيون": "docker_squash.lib.common.valid_docker_connection",
    "دوكير_سكواش_يرورس_خطأ": "docker_squash.errors.Error",
    "دوكير_سكواش_يرورس_سكواش_خطأ": "docker_squash.errors.SquashError",
    "دوكير_سكواش_يرورس_سكواش_ونيسيساري_خطأ": "docker_squash.errors.SquashUnnecessaryError",
    "دوكير_سكواش_يماج_تشدير": "docker_squash.image.Chdir",
    "دوكير_سكواش_يماج_يماج": "docker_squash.image.Image",
    "دوكير_سكواش_يماج_يماج_حمّل_سكواشيد_يماج": "docker_squash.image.Image.load_squashed_image",
    "دوكير_سكواش_يماج_يماج_سكواش": "docker_squash.image.Image.squash",
    "دوكير_سكواش_يماج_يماج_كلينوب": "docker_squash.image.Image.cleanup",
    "دوكير_سكواش_يماج_يماج_لير_باثس": "docker_squash.image.Image.layer_paths",
    "دوكير_سكواش_يماج_يماج_يكسبورت_تار_ارتشيف": "docker_squash.image.Image.export_tar_archive",
}

DOCKER_SQUASH_CONSTS = {
    "دوكير_سكواش_ف_1_يماج_V_1_يماج_فورمات": "docker_squash.v1_image.V1Image.FORMAT",
    "دوكير_سكواش_ف_2_يماج_V_2_يماج_فورمات": "docker_squash.v2_image.V2Image.FORMAT",
    "دوكير_سكواش_ليب_كومون_افتراضي_مهلة_ثوانٍ": "docker_squash.lib.common.DEFAULT_TIMEOUT_SECONDS",
}

IMPORT_MODULES = ['docker_squash', 'docker_squash.cli', 'docker_squash.errors', 'docker_squash.image', 'docker_squash.lib.common', 'docker_squash.squash', 'docker_squash.v1_image', 'docker_squash.v2_image']
IMPORT_CHECK = r"(?<![\w.])(?:docker_squash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCKER_SQUASH_HELP = [
    "# docker_squash - مكتبة docker_squash للغة APL",
]

_DOCKER_SQUASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docker_squash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCKER_SQUASH_CONSTS:
        return DOCKER_SQUASH_CONSTS[word]
    if word in DOCKER_SQUASH_FUNCS:
        return DOCKER_SQUASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCKER_SQUASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCKER_SQUASH_TOKEN.sub(_docker_squash_replace, text)
