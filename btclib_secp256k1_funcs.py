"""مولّد تلقائياً — مكتبة btclib_secp256k1 لـ APL.

مكتبة btclib_secp256k1 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية btclib_secp256k1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BTCLIB_SECP256K1_FUNCS = {
    "بتكليب_سيكب_256_ك_1_دسا_إلى_دير": "btclib_secp256k1.dsa.to_der",
    "بتكليب_سيكب_256_ك_1_دسا_إلى_كومباكت": "btclib_secp256k1.dsa.to_compact",
    "بتكليب_سيكب_256_ك_1_دسا_بارس_دير": "btclib_secp256k1.dsa.parse_der",
    "بتكليب_سيكب_256_ك_1_دسا_بارس_كومباكت": "btclib_secp256k1.dsa.parse_compact",
    "بتكليب_سيكب_256_ك_1_دسا_سيجن": "btclib_secp256k1.dsa.sign",
    "بتكليب_سيكب_256_ك_1_دسا_سيجناتور_فيريفي": "btclib_secp256k1.dsa.signature_verify",
    "بتكليب_سيكب_256_ك_1_دسا_سيرياليز_دير": "btclib_secp256k1.dsa.serialize_der",
    "بتكليب_سيكب_256_ك_1_دسا_سيرياليز_كومباكت": "btclib_secp256k1.dsa.serialize_compact",
    "بتكليب_سيكب_256_ك_1_دسا_فيريفي": "btclib_secp256k1.dsa.verify",
    "بتكليب_سيكب_256_ك_1_دسا_نورماليز": "btclib_secp256k1.dsa.normalize",
    "بتكليب_سيكب_256_ك_1_دسا_نونك_رفك_6979": "btclib_secp256k1.dsa.nonce_rfc6979",
    "بتكليب_سيكب_256_ك_1_دسا_هل_لو_ر": "btclib_secp256k1.dsa.is_low_r",
    "بتكليب_سيكب_256_ك_1_دسا_هل_لو_س": "btclib_secp256k1.dsa.is_low_s",
    "بتكليب_سيكب_256_ك_1_ريكوفيري_إلى_دير": "btclib_secp256k1.recovery.to_der",
    "بتكليب_سيكب_256_ك_1_ريكوفيري_بارس_كومباكت": "btclib_secp256k1.recovery.parse_compact",
    "بتكليب_سيكب_256_ك_1_ريكوفيري_ريكوفير": "btclib_secp256k1.recovery.recover",
    "بتكليب_سيكب_256_ك_1_ريكوفيري_سيجن": "btclib_secp256k1.recovery.sign",
    "بتكليب_سيكب_256_ك_1_ريكوفيري_سيرياليز_كومباكت": "btclib_secp256k1.recovery.serialize_compact",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بارس": "btclib_secp256k1.zkp.generator.parse",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_بليند_جينيراتور_بليند_مجموع": "btclib_secp256k1.zkp.generator.pedersen_blind_generator_blind_sum",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_بليند_مجموع": "btclib_secp256k1.zkp.generator.pedersen_blind_sum",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_فيريفي_تالي": "btclib_secp256k1.zkp.generator.pedersen_verify_tally",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_كوميت": "btclib_secp256k1.zkp.generator.pedersen_commit",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_كوميتمينت_بارس": "btclib_secp256k1.zkp.generator.pedersen_commitment_parse",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_كوميتمينت_سيرياليز": "btclib_secp256k1.zkp.generator.pedersen_commitment_serialize",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_جينيرات": "btclib_secp256k1.zkp.generator.generate",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_جينيرات_بلينديد": "btclib_secp256k1.zkp.generator.generate_blinded",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_سيرياليز": "btclib_secp256k1.zkp.generator.serialize",
    "بتكليب_سيكب_256_ك_1_زكب_جينيراتور_ه": "btclib_secp256k1.zkp.generator.h",
    "بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_أقصى_حجم": "btclib_secp256k1.zkp.rangeproof.max_size",
    "بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_بورومين_فيريفي": "btclib_secp256k1.zkp.rangeproof.borromean_verify",
    "بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_ريويند": "btclib_secp256k1.zkp.rangeproof.rewind",
    "بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_سيجن": "btclib_secp256k1.zkp.rangeproof.sign",
    "بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_فيريفي": "btclib_secp256k1.zkp.rangeproof.verify",
    "بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_معلومات": "btclib_secp256k1.zkp.rangeproof.info",
    "بتكليب_سيكب_256_ك_1_زكب_كونتيكست_تشيك": "btclib_secp256k1.zkp.context.check",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_اجنونك_بارس": "btclib_secp256k1.zkp.musig.aggnonce_parse",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_اجنونك_سيرياليز": "btclib_secp256k1.zkp.musig.aggnonce_serialize",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_ادابت": "btclib_secp256k1.zkp.musig.adapt",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_بارتيال_سيج_بارس": "btclib_secp256k1.zkp.musig.partial_sig_parse",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_بارتيال_سيج_سيرياليز": "btclib_secp256k1.zkp.musig.partial_sig_serialize",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_بوبنونك_بارس": "btclib_secp256k1.zkp.musig.pubnonce_parse",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_بوبنونك_سيرياليز": "btclib_secp256k1.zkp.musig.pubnonce_serialize",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_سيسيون": "btclib_secp256k1.zkp.musig.Session",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_سيسيون_بارتيال_سيج_اج": "btclib_secp256k1.zkp.musig.Session.partial_sig_agg",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_سيسيون_بارتيال_سيج_فيريفي": "btclib_secp256k1.zkp.musig.Session.partial_sig_verify",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_سيسيون_نونك_باريتي": "btclib_secp256k1.zkp.musig.Session.nonce_parity",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_سيكريت_نونك": "btclib_secp256k1.zkp.musig.SecretNonce",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_سيكريت_نونك_بارتيال_سيجن": "btclib_secp256k1.zkp.musig.SecretNonce.partial_sign",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_سيكريت_نونك_ويب": "btclib_secp256k1.zkp.musig.SecretNonce.wipe",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_مفتاح_اج_ذاكرة_مؤقتة": "btclib_secp256k1.zkp.musig.KeyAggCache",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_جلب": "btclib_secp256k1.zkp.musig.KeyAggCache.pubkey_get",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_كسونلي_تويك_أضف": "btclib_secp256k1.zkp.musig.KeyAggCache.pubkey_xonly_tweak_add",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_يك_تويك_أضف": "btclib_secp256k1.zkp.musig.KeyAggCache.pubkey_ec_tweak_add",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_نونك_اج": "btclib_secp256k1.zkp.musig.nonce_agg",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_نونك_جين": "btclib_secp256k1.zkp.musig.nonce_gen",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_نونك_جين_كاونتير": "btclib_secp256k1.zkp.musig.nonce_gen_counter",
    "بتكليب_سيكب_256_ك_1_زكب_موسيج_يكستراكت_ادابتور": "btclib_secp256k1.zkp.musig.extract_adaptor",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_ادابتور_ديكريبت": "btclib_secp256k1.zkp.ecdsa_adaptor.decrypt",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_ادابتور_ريكوفير": "btclib_secp256k1.zkp.ecdsa_adaptor.recover",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_ادابتور_فيريفي": "btclib_secp256k1.zkp.ecdsa_adaptor.verify",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_ادابتور_ينكريبت": "btclib_secp256k1.zkp.ecdsa_adaptor.encrypt",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_انتي_يكسفيل_سيجن": "btclib_secp256k1.zkp.ecdsa_s2c.anti_exfil_sign",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_انتي_يكسفيل_سيجنير_كوميت": "btclib_secp256k1.zkp.ecdsa_s2c.anti_exfil_signer_commit",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_انتي_يكسفيل_هوست_فيريفي": "btclib_secp256k1.zkp.ecdsa_s2c.anti_exfil_host_verify",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_انتي_يكسفيل_هوست_كوميت": "btclib_secp256k1.zkp.ecdsa_s2c.anti_exfil_host_commit",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_سيجن": "btclib_secp256k1.zkp.ecdsa_s2c.sign",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_فيريفي_كوميت": "btclib_secp256k1.zkp.ecdsa_s2c.verify_commit",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_وبينينج_بارس": "btclib_secp256k1.zkp.ecdsa_s2c.opening_parse",
    "بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_وبينينج_سيرياليز": "btclib_secp256k1.zkp.ecdsa_s2c.opening_serialize",
    "بتكليب_سيكب_256_ك_1_سا_سيجن": "btclib_secp256k1.ssa.sign",
    "بتكليب_سيكب_256_ك_1_سا_سيجن_كوستوم": "btclib_secp256k1.ssa.sign_custom",
    "بتكليب_سيكب_256_ك_1_سا_سيجنير": "btclib_secp256k1.ssa.Signer",
    "بتكليب_سيكب_256_ك_1_سا_سيجنير_بوبكي": "btclib_secp256k1.ssa.Signer.pubkey",
    "بتكليب_سيكب_256_ك_1_سا_سيجنير_سيجن": "btclib_secp256k1.ssa.Signer.sign",
    "بتكليب_سيكب_256_ك_1_سا_سيجنير_سيجن_كوستوم": "btclib_secp256k1.ssa.Signer.sign_custom",
    "بتكليب_سيكب_256_ك_1_سا_سيجنير_ويب": "btclib_secp256k1.ssa.Signer.wipe",
    "بتكليب_سيكب_256_ك_1_سا_فيريفي": "btclib_secp256k1.ssa.verify",
    "بتكليب_سيكب_256_ك_1_سا_نونك_بيب_340": "btclib_secp256k1.ssa.nonce_bip340",
    "بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_إنشاء_اوتبوتس": "btclib_secp256k1.silentpayments.create_outputs",
    "بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_بارس_لابيل": "btclib_secp256k1.silentpayments.parse_label",
    "بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_بريفاوتس_سوماري": "btclib_secp256k1.silentpayments.prevouts_summary",
    "بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_سكان_اوتبوتس": "btclib_secp256k1.silentpayments.scan_outputs",
    "بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_سيرياليز_لابيل": "btclib_secp256k1.silentpayments.serialize_label",
    "بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_لابيل": "btclib_secp256k1.silentpayments.label",
    "بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_لابيليد_سبيند_بوبكي": "btclib_secp256k1.silentpayments.labeled_spend_pubkey",
    "بتكليب_سيكب_256_ك_1_كسونلي_إلى_بوبكي": "btclib_secp256k1.xonly.to_pubkey",
    "بتكليب_سيكب_256_ك_1_كسونلي_بارس": "btclib_secp256k1.xonly.parse",
    "بتكليب_سيكب_256_ك_1_كسونلي_برفكي_تويك_أضف": "btclib_secp256k1.xonly.prvkey_tweak_add",
    "بتكليب_سيكب_256_ك_1_كسونلي_بوبكي_فيريفي": "btclib_secp256k1.xonly.pubkey_verify",
    "بتكليب_سيكب_256_ك_1_كسونلي_تويك_أضف": "btclib_secp256k1.xonly.tweak_add",
    "بتكليب_سيكب_256_ك_1_كسونلي_تويك_أضف_تشيك": "btclib_secp256k1.xonly.tweak_add_check",
    "بتكليب_سيكب_256_ك_1_كسونلي_سيرياليز": "btclib_secp256k1.xonly.serialize",
    "بتكليب_سيكب_256_ك_1_كسونلي_فروم_برفكي": "btclib_secp256k1.xonly.from_prvkey",
    "بتكليب_سيكب_256_ك_1_كسونلي_فروم_بوبكي": "btclib_secp256k1.xonly.from_pubkey",
    "بتكليب_سيكب_256_ك_1_كسونلي_فروم_كيبير": "btclib_secp256k1.xonly.from_keypair",
    "بتكليب_سيكب_256_ك_1_كونتيكست_تشيك": "btclib_secp256k1.context.check",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بارس": "btclib_secp256k1.keys.parse",
    "بتكليب_سيكب_256_ك_1_مفاتيح_برفكي_تويك_أضف": "btclib_secp256k1.keys.prvkey_tweak_add",
    "بتكليب_سيكب_256_ك_1_مفاتيح_برفكي_تويك_مول": "btclib_secp256k1.keys.prvkey_tweak_mul",
    "بتكليب_سيكب_256_ك_1_مفاتيح_برفكي_فيريفي": "btclib_secp256k1.keys.prvkey_verify",
    "بتكليب_سيكب_256_ك_1_مفاتيح_برفكي_نيجات": "btclib_secp256k1.keys.prvkey_negate",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_أضف": "btclib_secp256k1.keys.pubkey_tweak_add",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_سلسلة": "btclib_secp256k1.keys.PubkeyTweakChain",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_سلسلة_بوبكي": "btclib_secp256k1.keys.PubkeyTweakChain.pubkey",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_سلسلة_تويك_أضف": "btclib_secp256k1.keys.PubkeyTweakChain.tweak_add",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_مول": "btclib_secp256k1.keys.pubkey_tweak_mul",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_مول_مجموع": "btclib_secp256k1.keys.pubkey_tweak_mul_sum",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_رتّب": "btclib_secp256k1.keys.pubkey_sort",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_فروم_برفكي": "btclib_secp256k1.keys.pubkey_from_prvkey",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_فيريفي": "btclib_secp256k1.keys.pubkey_verify",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_كمب": "btclib_secp256k1.keys.pubkey_cmp",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_كومبين": "btclib_secp256k1.keys.pubkey_combine",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_مجموع": "btclib_secp256k1.keys.pubkey_sum",
    "بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_نيجات": "btclib_secp256k1.keys.pubkey_negate",
    "بتكليب_سيكب_256_ك_1_مفاتيح_ريسيرياليز": "btclib_secp256k1.keys.reserialize",
    "بتكليب_سيكب_256_ك_1_مفاتيح_سيرياليز": "btclib_secp256k1.keys.serialize",
    "بتكليب_سيكب_256_ك_1_موسيج_اجنونك_بارس": "btclib_secp256k1.musig.aggnonce_parse",
    "بتكليب_سيكب_256_ك_1_موسيج_اجنونك_سيرياليز": "btclib_secp256k1.musig.aggnonce_serialize",
    "بتكليب_سيكب_256_ك_1_موسيج_بارتيال_سيج_بارس": "btclib_secp256k1.musig.partial_sig_parse",
    "بتكليب_سيكب_256_ك_1_موسيج_بارتيال_سيج_سيرياليز": "btclib_secp256k1.musig.partial_sig_serialize",
    "بتكليب_سيكب_256_ك_1_موسيج_بوبنونك_بارس": "btclib_secp256k1.musig.pubnonce_parse",
    "بتكليب_سيكب_256_ك_1_موسيج_بوبنونك_سيرياليز": "btclib_secp256k1.musig.pubnonce_serialize",
    "بتكليب_سيكب_256_ك_1_موسيج_سيسيون": "btclib_secp256k1.musig.Session",
    "بتكليب_سيكب_256_ك_1_موسيج_سيسيون_بارتيال_سيج_اج": "btclib_secp256k1.musig.Session.partial_sig_agg",
    "بتكليب_سيكب_256_ك_1_موسيج_سيسيون_بارتيال_سيج_فيريفي": "btclib_secp256k1.musig.Session.partial_sig_verify",
    "بتكليب_سيكب_256_ك_1_موسيج_سيكريت_نونك": "btclib_secp256k1.musig.SecretNonce",
    "بتكليب_سيكب_256_ك_1_موسيج_سيكريت_نونك_بارتيال_سيجن": "btclib_secp256k1.musig.SecretNonce.partial_sign",
    "بتكليب_سيكب_256_ك_1_موسيج_سيكريت_نونك_ويب": "btclib_secp256k1.musig.SecretNonce.wipe",
    "بتكليب_سيكب_256_ك_1_موسيج_مفتاح_اج_ذاكرة_مؤقتة": "btclib_secp256k1.musig.KeyAggCache",
    "بتكليب_سيكب_256_ك_1_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_جلب": "btclib_secp256k1.musig.KeyAggCache.pubkey_get",
    "بتكليب_سيكب_256_ك_1_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_كسونلي_تويك_أضف": "btclib_secp256k1.musig.KeyAggCache.pubkey_xonly_tweak_add",
    "بتكليب_سيكب_256_ك_1_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_يك_تويك_أضف": "btclib_secp256k1.musig.KeyAggCache.pubkey_ec_tweak_add",
    "بتكليب_سيكب_256_ك_1_موسيج_نونك_اج": "btclib_secp256k1.musig.nonce_agg",
    "بتكليب_سيكب_256_ك_1_موسيج_نونك_جين": "btclib_secp256k1.musig.nonce_gen",
    "بتكليب_سيكب_256_ك_1_موسيج_نونك_جين_كاونتير": "btclib_secp256k1.musig.nonce_gen_counter",
    "بتكليب_سيكب_256_ك_1_هاشيس_تاجيد_شا_256": "btclib_secp256k1.hashes.tagged_sha256",
    "بتكليب_سيكب_256_ك_1_يكده_شاريد_بوينت": "btclib_secp256k1.ecdh.shared_point",
    "بتكليب_سيكب_256_ك_1_يكده_شاريد_سيكريت": "btclib_secp256k1.ecdh.shared_secret",
    "بتكليب_سيكب_256_ك_1_يلسويفت_إنشاء": "btclib_secp256k1.ellswift.create",
    "بتكليب_سيكب_256_ك_1_يلسويفت_ديكود": "btclib_secp256k1.ellswift.decode",
    "بتكليب_سيكب_256_ك_1_يلسويفت_كسده": "btclib_secp256k1.ellswift.xdh",
    "بتكليب_سيكب_256_ك_1_يلسويفت_ينكود": "btclib_secp256k1.ellswift.encode",
}

BTCLIB_SECP256K1_CONSTS = {
    "بتكليب_سيكب_256_ك_1_TYPE_تشيكينج": "btclib_secp256k1.TYPE_CHECKING",
    "بتكليب_سيكب_256_ك_1_زكب_TYPE_تشيكينج": "btclib_secp256k1.zkp.TYPE_CHECKING",
    "بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_MAX_ميساج_LEN": "btclib_secp256k1.zkp.rangeproof.MAX_MESSAGE_LEN",
    "بتكليب_سيكب_256_ك_1_زكب_كونتيكست_TYPE_تشيكينج": "btclib_secp256k1.zkp.context.TYPE_CHECKING",
    "بتكليب_سيكب_256_ك_1_سا_يكسترابارامس_MAGIC": "btclib_secp256k1.ssa.EXTRAPARAMS_MAGIC",
    "بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_LABEL_SIZE": "btclib_secp256k1.silentpayments.LABEL_SIZE",
    "بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_سوماري_SIZE": "btclib_secp256k1.silentpayments.SUMMARY_SIZE",
    "بتكليب_سيكب_256_ك_1_مفاتيح_كومبريسيد": "btclib_secp256k1.keys.COMPRESSED",
    "بتكليب_سيكب_256_ك_1_مفاتيح_ونكومبريسيد": "btclib_secp256k1.keys.UNCOMPRESSED",
}

IMPORT_MODULES = ['btclib_secp256k1', 'btclib_secp256k1.context', 'btclib_secp256k1.dsa', 'btclib_secp256k1.ecdh', 'btclib_secp256k1.ellswift', 'btclib_secp256k1.hashes', 'btclib_secp256k1.keys', 'btclib_secp256k1.musig', 'btclib_secp256k1.recovery', 'btclib_secp256k1.silentpayments', 'btclib_secp256k1.ssa', 'btclib_secp256k1.xonly', 'btclib_secp256k1.zkp', 'btclib_secp256k1.zkp.context', 'btclib_secp256k1.zkp.ecdsa_adaptor', 'btclib_secp256k1.zkp.ecdsa_s2c', 'btclib_secp256k1.zkp.generator', 'btclib_secp256k1.zkp.musig', 'btclib_secp256k1.zkp.rangeproof']
IMPORT_CHECK = r"(?<![\w.])(?:btclib_secp256k1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BTCLIB_SECP256K1_HELP = [
    "# btclib_secp256k1 - مكتبة btclib_secp256k1 للغة APL",
]

_BTCLIB_SECP256K1_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _btclib_secp256k1_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BTCLIB_SECP256K1_CONSTS:
        return BTCLIB_SECP256K1_CONSTS[word]
    if word in BTCLIB_SECP256K1_FUNCS:
        return BTCLIB_SECP256K1_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BTCLIB_SECP256K1_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BTCLIB_SECP256K1_TOKEN.sub(_btclib_secp256k1_replace, text)
