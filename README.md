# مكتبة btclib_secp256k1 للغة APL

مكتبة btclib_secp256k1 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `btclib_secp256k1`.

## التثبيت

```
عمار مكتبة تحميل btclib_secp256k1
```

أو من داخل مشروعك:

```apl
استورد btclib_secp256k1
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `btclib_secp256k1`، فلازم تكون متسطبة:

```
pip install btclib-secp256k1
```

## الكلمات اللي بتضيفها

**152 عنصراً عربياً** (الدوال: 143، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بتكليب_سيكب_256_ك_1_دسا_إلى_دير` | `btclib_secp256k1.dsa.to_der` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_إلى_كومباكت` | `btclib_secp256k1.dsa.to_compact` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_بارس_دير` | `btclib_secp256k1.dsa.parse_der` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_بارس_كومباكت` | `btclib_secp256k1.dsa.parse_compact` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_سيجن` | `btclib_secp256k1.dsa.sign` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_سيجناتور_فيريفي` | `btclib_secp256k1.dsa.signature_verify` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_سيرياليز_دير` | `btclib_secp256k1.dsa.serialize_der` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_سيرياليز_كومباكت` | `btclib_secp256k1.dsa.serialize_compact` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_فيريفي` | `btclib_secp256k1.dsa.verify` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_نورماليز` | `btclib_secp256k1.dsa.normalize` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_نونك_رفك_6979` | `btclib_secp256k1.dsa.nonce_rfc6979` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_هل_لو_ر` | `btclib_secp256k1.dsa.is_low_r` | دالة |
| `بتكليب_سيكب_256_ك_1_دسا_هل_لو_س` | `btclib_secp256k1.dsa.is_low_s` | دالة |
| `بتكليب_سيكب_256_ك_1_ريكوفيري_إلى_دير` | `btclib_secp256k1.recovery.to_der` | دالة |
| `بتكليب_سيكب_256_ك_1_ريكوفيري_بارس_كومباكت` | `btclib_secp256k1.recovery.parse_compact` | دالة |
| `بتكليب_سيكب_256_ك_1_ريكوفيري_ريكوفير` | `btclib_secp256k1.recovery.recover` | دالة |
| `بتكليب_سيكب_256_ك_1_ريكوفيري_سيجن` | `btclib_secp256k1.recovery.sign` | دالة |
| `بتكليب_سيكب_256_ك_1_ريكوفيري_سيرياليز_كومباكت` | `btclib_secp256k1.recovery.serialize_compact` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بارس` | `btclib_secp256k1.zkp.generator.parse` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_بليند_جينيراتور_بليند_مجموع` | `btclib_secp256k1.zkp.generator.pedersen_blind_generator_blind_sum` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_بليند_مجموع` | `btclib_secp256k1.zkp.generator.pedersen_blind_sum` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_فيريفي_تالي` | `btclib_secp256k1.zkp.generator.pedersen_verify_tally` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_كوميت` | `btclib_secp256k1.zkp.generator.pedersen_commit` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_كوميتمينت_بارس` | `btclib_secp256k1.zkp.generator.pedersen_commitment_parse` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_بيديرسين_كوميتمينت_سيرياليز` | `btclib_secp256k1.zkp.generator.pedersen_commitment_serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_جينيرات` | `btclib_secp256k1.zkp.generator.generate` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_جينيرات_بلينديد` | `btclib_secp256k1.zkp.generator.generate_blinded` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_سيرياليز` | `btclib_secp256k1.zkp.generator.serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_جينيراتور_ه` | `btclib_secp256k1.zkp.generator.h` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_أقصى_حجم` | `btclib_secp256k1.zkp.rangeproof.max_size` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_بورومين_فيريفي` | `btclib_secp256k1.zkp.rangeproof.borromean_verify` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_ريويند` | `btclib_secp256k1.zkp.rangeproof.rewind` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_سيجن` | `btclib_secp256k1.zkp.rangeproof.sign` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_فيريفي` | `btclib_secp256k1.zkp.rangeproof.verify` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_معلومات` | `btclib_secp256k1.zkp.rangeproof.info` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_كونتيكست_تشيك` | `btclib_secp256k1.zkp.context.check` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_اجنونك_بارس` | `btclib_secp256k1.zkp.musig.aggnonce_parse` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_اجنونك_سيرياليز` | `btclib_secp256k1.zkp.musig.aggnonce_serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_ادابت` | `btclib_secp256k1.zkp.musig.adapt` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_بارتيال_سيج_بارس` | `btclib_secp256k1.zkp.musig.partial_sig_parse` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_بارتيال_سيج_سيرياليز` | `btclib_secp256k1.zkp.musig.partial_sig_serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_بوبنونك_بارس` | `btclib_secp256k1.zkp.musig.pubnonce_parse` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_بوبنونك_سيرياليز` | `btclib_secp256k1.zkp.musig.pubnonce_serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_سيسيون` | `btclib_secp256k1.zkp.musig.Session` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_سيسيون_بارتيال_سيج_اج` | `btclib_secp256k1.zkp.musig.Session.partial_sig_agg` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_سيسيون_بارتيال_سيج_فيريفي` | `btclib_secp256k1.zkp.musig.Session.partial_sig_verify` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_سيسيون_نونك_باريتي` | `btclib_secp256k1.zkp.musig.Session.nonce_parity` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_سيكريت_نونك` | `btclib_secp256k1.zkp.musig.SecretNonce` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_سيكريت_نونك_بارتيال_سيجن` | `btclib_secp256k1.zkp.musig.SecretNonce.partial_sign` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_سيكريت_نونك_ويب` | `btclib_secp256k1.zkp.musig.SecretNonce.wipe` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_مفتاح_اج_ذاكرة_مؤقتة` | `btclib_secp256k1.zkp.musig.KeyAggCache` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_جلب` | `btclib_secp256k1.zkp.musig.KeyAggCache.pubkey_get` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_كسونلي_تويك_أضف` | `btclib_secp256k1.zkp.musig.KeyAggCache.pubkey_xonly_tweak_add` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_يك_تويك_أضف` | `btclib_secp256k1.zkp.musig.KeyAggCache.pubkey_ec_tweak_add` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_نونك_اج` | `btclib_secp256k1.zkp.musig.nonce_agg` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_نونك_جين` | `btclib_secp256k1.zkp.musig.nonce_gen` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_نونك_جين_كاونتير` | `btclib_secp256k1.zkp.musig.nonce_gen_counter` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_موسيج_يكستراكت_ادابتور` | `btclib_secp256k1.zkp.musig.extract_adaptor` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_ادابتور_ديكريبت` | `btclib_secp256k1.zkp.ecdsa_adaptor.decrypt` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_ادابتور_ريكوفير` | `btclib_secp256k1.zkp.ecdsa_adaptor.recover` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_ادابتور_فيريفي` | `btclib_secp256k1.zkp.ecdsa_adaptor.verify` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_ادابتور_ينكريبت` | `btclib_secp256k1.zkp.ecdsa_adaptor.encrypt` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_انتي_يكسفيل_سيجن` | `btclib_secp256k1.zkp.ecdsa_s2c.anti_exfil_sign` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_انتي_يكسفيل_سيجنير_كوميت` | `btclib_secp256k1.zkp.ecdsa_s2c.anti_exfil_signer_commit` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_انتي_يكسفيل_هوست_فيريفي` | `btclib_secp256k1.zkp.ecdsa_s2c.anti_exfil_host_verify` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_انتي_يكسفيل_هوست_كوميت` | `btclib_secp256k1.zkp.ecdsa_s2c.anti_exfil_host_commit` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_سيجن` | `btclib_secp256k1.zkp.ecdsa_s2c.sign` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_فيريفي_كوميت` | `btclib_secp256k1.zkp.ecdsa_s2c.verify_commit` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_وبينينج_بارس` | `btclib_secp256k1.zkp.ecdsa_s2c.opening_parse` | دالة |
| `بتكليب_سيكب_256_ك_1_زكب_يكدسا_س_2_ك_وبينينج_سيرياليز` | `btclib_secp256k1.zkp.ecdsa_s2c.opening_serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_سا_سيجن` | `btclib_secp256k1.ssa.sign` | دالة |
| `بتكليب_سيكب_256_ك_1_سا_سيجن_كوستوم` | `btclib_secp256k1.ssa.sign_custom` | دالة |
| `بتكليب_سيكب_256_ك_1_سا_سيجنير` | `btclib_secp256k1.ssa.Signer` | دالة |
| `بتكليب_سيكب_256_ك_1_سا_سيجنير_بوبكي` | `btclib_secp256k1.ssa.Signer.pubkey` | دالة |
| `بتكليب_سيكب_256_ك_1_سا_سيجنير_سيجن` | `btclib_secp256k1.ssa.Signer.sign` | دالة |
| `بتكليب_سيكب_256_ك_1_سا_سيجنير_سيجن_كوستوم` | `btclib_secp256k1.ssa.Signer.sign_custom` | دالة |
| `بتكليب_سيكب_256_ك_1_سا_سيجنير_ويب` | `btclib_secp256k1.ssa.Signer.wipe` | دالة |
| `بتكليب_سيكب_256_ك_1_سا_فيريفي` | `btclib_secp256k1.ssa.verify` | دالة |
| `بتكليب_سيكب_256_ك_1_سا_نونك_بيب_340` | `btclib_secp256k1.ssa.nonce_bip340` | دالة |
| `بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_إنشاء_اوتبوتس` | `btclib_secp256k1.silentpayments.create_outputs` | دالة |
| `بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_بارس_لابيل` | `btclib_secp256k1.silentpayments.parse_label` | دالة |
| `بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_بريفاوتس_سوماري` | `btclib_secp256k1.silentpayments.prevouts_summary` | دالة |
| `بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_سكان_اوتبوتس` | `btclib_secp256k1.silentpayments.scan_outputs` | دالة |
| `بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_سيرياليز_لابيل` | `btclib_secp256k1.silentpayments.serialize_label` | دالة |
| `بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_لابيل` | `btclib_secp256k1.silentpayments.label` | دالة |
| `بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_لابيليد_سبيند_بوبكي` | `btclib_secp256k1.silentpayments.labeled_spend_pubkey` | دالة |
| `بتكليب_سيكب_256_ك_1_كسونلي_إلى_بوبكي` | `btclib_secp256k1.xonly.to_pubkey` | دالة |
| `بتكليب_سيكب_256_ك_1_كسونلي_بارس` | `btclib_secp256k1.xonly.parse` | دالة |
| `بتكليب_سيكب_256_ك_1_كسونلي_برفكي_تويك_أضف` | `btclib_secp256k1.xonly.prvkey_tweak_add` | دالة |
| `بتكليب_سيكب_256_ك_1_كسونلي_بوبكي_فيريفي` | `btclib_secp256k1.xonly.pubkey_verify` | دالة |
| `بتكليب_سيكب_256_ك_1_كسونلي_تويك_أضف` | `btclib_secp256k1.xonly.tweak_add` | دالة |
| `بتكليب_سيكب_256_ك_1_كسونلي_تويك_أضف_تشيك` | `btclib_secp256k1.xonly.tweak_add_check` | دالة |
| `بتكليب_سيكب_256_ك_1_كسونلي_سيرياليز` | `btclib_secp256k1.xonly.serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_كسونلي_فروم_برفكي` | `btclib_secp256k1.xonly.from_prvkey` | دالة |
| `بتكليب_سيكب_256_ك_1_كسونلي_فروم_بوبكي` | `btclib_secp256k1.xonly.from_pubkey` | دالة |
| `بتكليب_سيكب_256_ك_1_كسونلي_فروم_كيبير` | `btclib_secp256k1.xonly.from_keypair` | دالة |
| `بتكليب_سيكب_256_ك_1_كونتيكست_تشيك` | `btclib_secp256k1.context.check` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بارس` | `btclib_secp256k1.keys.parse` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_برفكي_تويك_أضف` | `btclib_secp256k1.keys.prvkey_tweak_add` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_برفكي_تويك_مول` | `btclib_secp256k1.keys.prvkey_tweak_mul` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_برفكي_فيريفي` | `btclib_secp256k1.keys.prvkey_verify` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_برفكي_نيجات` | `btclib_secp256k1.keys.prvkey_negate` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_أضف` | `btclib_secp256k1.keys.pubkey_tweak_add` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_سلسلة` | `btclib_secp256k1.keys.PubkeyTweakChain` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_سلسلة_بوبكي` | `btclib_secp256k1.keys.PubkeyTweakChain.pubkey` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_سلسلة_تويك_أضف` | `btclib_secp256k1.keys.PubkeyTweakChain.tweak_add` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_مول` | `btclib_secp256k1.keys.pubkey_tweak_mul` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_تويك_مول_مجموع` | `btclib_secp256k1.keys.pubkey_tweak_mul_sum` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_رتّب` | `btclib_secp256k1.keys.pubkey_sort` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_فروم_برفكي` | `btclib_secp256k1.keys.pubkey_from_prvkey` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_فيريفي` | `btclib_secp256k1.keys.pubkey_verify` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_كمب` | `btclib_secp256k1.keys.pubkey_cmp` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_كومبين` | `btclib_secp256k1.keys.pubkey_combine` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_مجموع` | `btclib_secp256k1.keys.pubkey_sum` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_بوبكي_نيجات` | `btclib_secp256k1.keys.pubkey_negate` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_ريسيرياليز` | `btclib_secp256k1.keys.reserialize` | دالة |
| `بتكليب_سيكب_256_ك_1_مفاتيح_سيرياليز` | `btclib_secp256k1.keys.serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_اجنونك_بارس` | `btclib_secp256k1.musig.aggnonce_parse` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_اجنونك_سيرياليز` | `btclib_secp256k1.musig.aggnonce_serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_بارتيال_سيج_بارس` | `btclib_secp256k1.musig.partial_sig_parse` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_بارتيال_سيج_سيرياليز` | `btclib_secp256k1.musig.partial_sig_serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_بوبنونك_بارس` | `btclib_secp256k1.musig.pubnonce_parse` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_بوبنونك_سيرياليز` | `btclib_secp256k1.musig.pubnonce_serialize` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_سيسيون` | `btclib_secp256k1.musig.Session` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_سيسيون_بارتيال_سيج_اج` | `btclib_secp256k1.musig.Session.partial_sig_agg` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_سيسيون_بارتيال_سيج_فيريفي` | `btclib_secp256k1.musig.Session.partial_sig_verify` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_سيكريت_نونك` | `btclib_secp256k1.musig.SecretNonce` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_سيكريت_نونك_بارتيال_سيجن` | `btclib_secp256k1.musig.SecretNonce.partial_sign` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_سيكريت_نونك_ويب` | `btclib_secp256k1.musig.SecretNonce.wipe` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_مفتاح_اج_ذاكرة_مؤقتة` | `btclib_secp256k1.musig.KeyAggCache` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_جلب` | `btclib_secp256k1.musig.KeyAggCache.pubkey_get` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_كسونلي_تويك_أضف` | `btclib_secp256k1.musig.KeyAggCache.pubkey_xonly_tweak_add` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_مفتاح_اج_ذاكرة_مؤقتة_بوبكي_يك_تويك_أضف` | `btclib_secp256k1.musig.KeyAggCache.pubkey_ec_tweak_add` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_نونك_اج` | `btclib_secp256k1.musig.nonce_agg` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_نونك_جين` | `btclib_secp256k1.musig.nonce_gen` | دالة |
| `بتكليب_سيكب_256_ك_1_موسيج_نونك_جين_كاونتير` | `btclib_secp256k1.musig.nonce_gen_counter` | دالة |
| `بتكليب_سيكب_256_ك_1_هاشيس_تاجيد_شا_256` | `btclib_secp256k1.hashes.tagged_sha256` | دالة |
| `بتكليب_سيكب_256_ك_1_يكده_شاريد_بوينت` | `btclib_secp256k1.ecdh.shared_point` | دالة |
| `بتكليب_سيكب_256_ك_1_يكده_شاريد_سيكريت` | `btclib_secp256k1.ecdh.shared_secret` | دالة |
| `بتكليب_سيكب_256_ك_1_يلسويفت_إنشاء` | `btclib_secp256k1.ellswift.create` | دالة |
| `بتكليب_سيكب_256_ك_1_يلسويفت_ديكود` | `btclib_secp256k1.ellswift.decode` | دالة |
| `بتكليب_سيكب_256_ك_1_يلسويفت_كسده` | `btclib_secp256k1.ellswift.xdh` | دالة |
| `بتكليب_سيكب_256_ك_1_يلسويفت_ينكود` | `btclib_secp256k1.ellswift.encode` | دالة |
| `بتكليب_سيكب_256_ك_1_TYPE_تشيكينج` | `btclib_secp256k1.TYPE_CHECKING` | ثابت |
| `بتكليب_سيكب_256_ك_1_زكب_TYPE_تشيكينج` | `btclib_secp256k1.zkp.TYPE_CHECKING` | ثابت |
| `بتكليب_سيكب_256_ك_1_زكب_رانجيبروف_MAX_ميساج_LEN` | `btclib_secp256k1.zkp.rangeproof.MAX_MESSAGE_LEN` | ثابت |
| `بتكليب_سيكب_256_ك_1_زكب_كونتيكست_TYPE_تشيكينج` | `btclib_secp256k1.zkp.context.TYPE_CHECKING` | ثابت |
| `بتكليب_سيكب_256_ك_1_سا_يكسترابارامس_MAGIC` | `btclib_secp256k1.ssa.EXTRAPARAMS_MAGIC` | ثابت |
| `بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_LABEL_SIZE` | `btclib_secp256k1.silentpayments.LABEL_SIZE` | ثابت |
| `بتكليب_سيكب_256_ك_1_سيلينتبيمينتس_سوماري_SIZE` | `btclib_secp256k1.silentpayments.SUMMARY_SIZE` | ثابت |
| `بتكليب_سيكب_256_ك_1_مفاتيح_كومبريسيد` | `btclib_secp256k1.keys.COMPRESSED` | ثابت |
| `بتكليب_سيكب_256_ك_1_مفاتيح_ونكومبريسيد` | `btclib_secp256k1.keys.UNCOMPRESSED` | ثابت |
