"""مولّد تلقائياً — مكتبة pycolmap لـ APL.

مكتبة pycolmap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycolmap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCOLMAP_FUNCS = {
    "بيكولماب_بانوراما_إنشاء_بانو_ريج_إعداد": "pycolmap.panorama.create_pano_rig_config",
    "بيكولماب_بانوراما_إنشاء_فيرتوال_كاميرا": "pycolmap.panorama.create_virtual_camera",
    "بيكولماب_بانوراما_بانو_بروسيسور": "pycolmap.panorama.PanoProcessor",
    "بيكولماب_بانوراما_بانو_بروسيسور_بروسيس": "pycolmap.panorama.PanoProcessor.process",
    "بيكولماب_بانوراما_بانو_بروسيسور_قسّم_يماج_اسم": "pycolmap.panorama.PanoProcessor.split_image_name",
    "بيكولماب_بانوراما_بانو_بروسيسور_كونفيرت_إلى_يكويريكتانجولار": "pycolmap.panorama.PanoProcessor.convert_to_equirectangular",
    "بيكولماب_بانوراما_بانو_ريندير_خيارات": "pycolmap.panorama.PanoRenderOptions",
    "بيكولماب_بانوراما_بانو_ريندير_نوع": "pycolmap.panorama.PanoRenderType",
    "بيكولماب_بانوراما_بانوراما_ريكونستروكتيون_خيارات": "pycolmap.panorama.PanoramaReconstructionOptions",
    "بيكولماب_بانوراما_تيست_تيست_جلب_فيرتوال_روتاتيونس": "pycolmap.panorama_test.test_get_virtual_rotations",
    "بيكولماب_بانوراما_تيست_تيست_صفّي_داتاباس_حسب_كوفيسيبيليتي": "pycolmap.panorama_test.test_filter_database_by_covisibility",
    "بيكولماب_بانوراما_جلب_فيرتوال_روتاتيونس": "pycolmap.panorama.get_virtual_rotations",
    "بيكولماب_بانوراما_جلب_فيرتوال_كاميرا_ريس": "pycolmap.panorama.get_virtual_camera_rays",
    "بيكولماب_بانوراما_ريكونستروكت": "pycolmap.panorama.reconstruct",
    "بيكولماب_بانوراما_ريندير_بيرسبيكتيف_يماجيس": "pycolmap.panorama.render_perspective_images",
    "بيكولماب_بانوراما_سفيريكال_يمج_فروم_كام": "pycolmap.panorama.spherical_img_from_cam",
    "بيكولماب_بانوراما_شغّل_بيرسبيكتيف": "pycolmap.panorama.run_perspective",
    "بيكولماب_بانوراما_شغّل_سفيريكال": "pycolmap.panorama.run_spherical",
    "بيكولماب_بانوراما_شغّل_ماتشير": "pycolmap.panorama.run_matcher",
    "بيكولماب_بانوراما_صفّي_داتاباس_حسب_كوفيسيبيليتي": "pycolmap.panorama.filter_database_by_covisibility",
    "بيكولماب_بانوراما_مابير": "pycolmap.panorama.Mapper",
    "بيكولماب_بانوراما_ماتشير": "pycolmap.panorama.Matcher",
    "بيكولماب_وتيلس_يمبورت_مودول_سيمبولس": "pycolmap.utils.import_module_symbols",
}

PYCOLMAP_CONSTS = {
    "بيكولماب_TYPE_تشيكينج": "pycolmap.TYPE_CHECKING",
    "بيكولماب_بانوراما_بانو_ريندير_نوع_بيرسبيكتيف_NON_وفيرلابينج": "pycolmap.panorama.PanoRenderType.PERSPECTIVE_NON_OVERLAPPING",
    "بيكولماب_بانوراما_بانو_ريندير_نوع_بيرسبيكتيف_وفيرلابينج": "pycolmap.panorama.PanoRenderType.PERSPECTIVE_OVERLAPPING",
    "بيكولماب_بانوراما_بانو_ريندير_نوع_سفيريكال": "pycolmap.panorama.PanoRenderType.SPHERICAL",
    "بيكولماب_بانوراما_مابير_جلوبال": "pycolmap.panorama.Mapper.GLOBAL",
    "بيكولماب_بانوراما_مابير_ينكريمينتال": "pycolmap.panorama.Mapper.INCREMENTAL",
    "بيكولماب_بانوراما_ماتشير_سباتيال": "pycolmap.panorama.Matcher.SPATIAL",
    "بيكولماب_بانوراما_ماتشير_سيكوينتيال": "pycolmap.panorama.Matcher.SEQUENTIAL",
    "بيكولماب_بانوراما_ماتشير_فوكابتري": "pycolmap.panorama.Matcher.VOCABTREE",
    "بيكولماب_بانوراما_ماتشير_يكسهاوستيف": "pycolmap.panorama.Matcher.EXHAUSTIVE",
    "بيكولماب_بيسيريس_TYPE_تشيكينج": "pycolmap.pyceres.TYPE_CHECKING",
    "بيكولماب_كوست_فونكتيونس_TYPE_تشيكينج": "pycolmap.cost_functions.TYPE_CHECKING",
    "بيكولماب_ينفاليد_IMAGE_ID": "pycolmap.INVALID_IMAGE_ID",
    "بيكولماب_ينفاليد_IMAGE_PAIR_ID": "pycolmap.INVALID_IMAGE_PAIR_ID",
    "بيكولماب_ينفاليد_POSE_PRIOR_ID": "pycolmap.INVALID_POSE_PRIOR_ID",
    "بيكولماب_ينفاليد_بوينت2د_IDX": "pycolmap.INVALID_POINT2D_IDX",
    "بيكولماب_ينفاليد_بوينت3د_ID": "pycolmap.INVALID_POINT3D_ID",
    "بيكولماب_ينفاليد_تيميستامب": "pycolmap.INVALID_TIMESTAMP",
    "بيكولماب_ينفاليد_كاميرا_ID": "pycolmap.INVALID_CAMERA_ID",
}

IMPORT_MODULES = ['pycolmap', 'pycolmap.cost_functions', 'pycolmap.panorama', 'pycolmap.panorama_test', 'pycolmap.pyceres', 'pycolmap.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pycolmap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCOLMAP_HELP = [
    "# pycolmap - مكتبة pycolmap للغة APL",
]

_PYCOLMAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycolmap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCOLMAP_CONSTS:
        return PYCOLMAP_CONSTS[word]
    if word in PYCOLMAP_FUNCS:
        return PYCOLMAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCOLMAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCOLMAP_TOKEN.sub(_pycolmap_replace, text)
