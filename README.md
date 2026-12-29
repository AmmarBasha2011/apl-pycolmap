Last updated: 2026-12-05

# مكتبة pycolmap للغة APL

مكتبة pycolmap للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pycolmap`.

## التثبيت

```
عمار مكتبة تحميل pycolmap
```

أو من داخل مشروعك:

```apl
استورد pycolmap
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pycolmap`، فلازم تكون متسطبة:

```
pip install pycolmap
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 23، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكولماب_بانوراما_إنشاء_بانو_ريج_إعداد` | `pycolmap.panorama.create_pano_rig_config` | دالة |
| `بيكولماب_بانوراما_إنشاء_فيرتوال_كاميرا` | `pycolmap.panorama.create_virtual_camera` | دالة |
| `بيكولماب_بانوراما_بانو_بروسيسور` | `pycolmap.panorama.PanoProcessor` | دالة |
| `بيكولماب_بانوراما_بانو_بروسيسور_بروسيس` | `pycolmap.panorama.PanoProcessor.process` | دالة |
| `بيكولماب_بانوراما_بانو_بروسيسور_قسّم_يماج_اسم` | `pycolmap.panorama.PanoProcessor.split_image_name` | دالة |
| `بيكولماب_بانوراما_بانو_بروسيسور_كونفيرت_إلى_يكويريكتانجولار` | `pycolmap.panorama.PanoProcessor.convert_to_equirectangular` | دالة |
| `بيكولماب_بانوراما_بانو_ريندير_خيارات` | `pycolmap.panorama.PanoRenderOptions` | دالة |
| `بيكولماب_بانوراما_بانو_ريندير_نوع` | `pycolmap.panorama.PanoRenderType` | دالة |
| `بيكولماب_بانوراما_بانوراما_ريكونستروكتيون_خيارات` | `pycolmap.panorama.PanoramaReconstructionOptions` | دالة |
| `بيكولماب_بانوراما_تيست_تيست_جلب_فيرتوال_روتاتيونس` | `pycolmap.panorama_test.test_get_virtual_rotations` | دالة |
| `بيكولماب_بانوراما_تيست_تيست_صفّي_داتاباس_حسب_كوفيسيبيليتي` | `pycolmap.panorama_test.test_filter_database_by_covisibility` | دالة |
| `بيكولماب_بانوراما_جلب_فيرتوال_روتاتيونس` | `pycolmap.panorama.get_virtual_rotations` | دالة |
| `بيكولماب_بانوراما_جلب_فيرتوال_كاميرا_ريس` | `pycolmap.panorama.get_virtual_camera_rays` | دالة |
| `بيكولماب_بانوراما_ريكونستروكت` | `pycolmap.panorama.reconstruct` | دالة |
| `بيكولماب_بانوراما_ريندير_بيرسبيكتيف_يماجيس` | `pycolmap.panorama.render_perspective_images` | دالة |
| `بيكولماب_بانوراما_سفيريكال_يمج_فروم_كام` | `pycolmap.panorama.spherical_img_from_cam` | دالة |
| `بيكولماب_بانوراما_شغّل_بيرسبيكتيف` | `pycolmap.panorama.run_perspective` | دالة |
| `بيكولماب_بانوراما_شغّل_سفيريكال` | `pycolmap.panorama.run_spherical` | دالة |
| `بيكولماب_بانوراما_شغّل_ماتشير` | `pycolmap.panorama.run_matcher` | دالة |
| `بيكولماب_بانوراما_صفّي_داتاباس_حسب_كوفيسيبيليتي` | `pycolmap.panorama.filter_database_by_covisibility` | دالة |
| `بيكولماب_بانوراما_مابير` | `pycolmap.panorama.Mapper` | دالة |
| `بيكولماب_بانوراما_ماتشير` | `pycolmap.panorama.Matcher` | دالة |
| `بيكولماب_وتيلس_يمبورت_مودول_سيمبولس` | `pycolmap.utils.import_module_symbols` | دالة |
| `بيكولماب_TYPE_تشيكينج` | `pycolmap.TYPE_CHECKING` | ثابت |
| `بيكولماب_بانوراما_بانو_ريندير_نوع_بيرسبيكتيف_NON_وفيرلابينج` | `pycolmap.panorama.PanoRenderType.PERSPECTIVE_NON_OVERLAPPING` | ثابت |
| `بيكولماب_بانوراما_بانو_ريندير_نوع_بيرسبيكتيف_وفيرلابينج` | `pycolmap.panorama.PanoRenderType.PERSPECTIVE_OVERLAPPING` | ثابت |
| `بيكولماب_بانوراما_بانو_ريندير_نوع_سفيريكال` | `pycolmap.panorama.PanoRenderType.SPHERICAL` | ثابت |
| `بيكولماب_بانوراما_مابير_جلوبال` | `pycolmap.panorama.Mapper.GLOBAL` | ثابت |
| `بيكولماب_بانوراما_مابير_ينكريمينتال` | `pycolmap.panorama.Mapper.INCREMENTAL` | ثابت |
| `بيكولماب_بانوراما_ماتشير_سباتيال` | `pycolmap.panorama.Matcher.SPATIAL` | ثابت |
| `بيكولماب_بانوراما_ماتشير_سيكوينتيال` | `pycolmap.panorama.Matcher.SEQUENTIAL` | ثابت |
| `بيكولماب_بانوراما_ماتشير_فوكابتري` | `pycolmap.panorama.Matcher.VOCABTREE` | ثابت |
| `بيكولماب_بانوراما_ماتشير_يكسهاوستيف` | `pycolmap.panorama.Matcher.EXHAUSTIVE` | ثابت |
| `بيكولماب_بيسيريس_TYPE_تشيكينج` | `pycolmap.pyceres.TYPE_CHECKING` | ثابت |
| `بيكولماب_كوست_فونكتيونس_TYPE_تشيكينج` | `pycolmap.cost_functions.TYPE_CHECKING` | ثابت |
| `بيكولماب_ينفاليد_IMAGE_ID` | `pycolmap.INVALID_IMAGE_ID` | ثابت |
| `بيكولماب_ينفاليد_IMAGE_PAIR_ID` | `pycolmap.INVALID_IMAGE_PAIR_ID` | ثابت |
| `بيكولماب_ينفاليد_POSE_PRIOR_ID` | `pycolmap.INVALID_POSE_PRIOR_ID` | ثابت |
| `بيكولماب_ينفاليد_بوينت2د_IDX` | `pycolmap.INVALID_POINT2D_IDX` | ثابت |
| `بيكولماب_ينفاليد_بوينت3د_ID` | `pycolmap.INVALID_POINT3D_ID` | ثابت |
| `بيكولماب_ينفاليد_تيميستامب` | `pycolmap.INVALID_TIMESTAMP` | ثابت |
| `بيكولماب_ينفاليد_كاميرا_ID` | `pycolmap.INVALID_CAMERA_ID` | ثابت |
