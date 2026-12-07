# مكتبة snipara_mcp للغة APL

مكتبة snipara_mcp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `snipara_mcp`.

## التثبيت

```
عمار مكتبة تحميل snipara_mcp
```

أو من داخل مشروعك:

```apl
استورد snipara_mcp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `snipara_mcp`، فلازم تكون متسطبة:

```
pip install snipara-mcp
```

## الكلمات اللي بتضيفها

**86 عنصراً عربياً** (الدوال: 67، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سنيبارا_مكب_اوث_احذف_توكين` | `snipara_mcp.auth.remove_token` | دالة |
| `سنيبارا_مكب_اوث_امسح_كل_توكينس` | `snipara_mcp.auth.clear_all_tokens` | دالة |
| `سنيبارا_مكب_اوث_جلب_ابي_ورل` | `snipara_mcp.auth.get_api_url` | دالة |
| `سنيبارا_مكب_اوث_جلب_اوث_هيدير` | `snipara_mcp.auth.get_auth_header` | دالة |
| `سنيبارا_مكب_اوث_جلب_ستوريد_توكين` | `snipara_mcp.auth.get_stored_token` | دالة |
| `سنيبارا_مكب_اوث_حمّل_توكينس` | `snipara_mcp.auth.load_tokens` | دالة |
| `سنيبارا_مكب_اوث_ديفيك_فلو_لوجين` | `snipara_mcp.auth.device_flow_login` | دالة |
| `سنيبارا_مكب_اوث_ريفريش_اكسيس_توكين` | `snipara_mcp.auth.refresh_access_token` | دالة |
| `سنيبارا_مكب_اوث_ساف_توكينس` | `snipara_mcp.auth.save_tokens` | دالة |
| `سنيبارا_مكب_اوث_ستاتوس_كلي` | `snipara_mcp.auth.status_cli` | دالة |
| `سنيبارا_مكب_اوث_ستور_توكين` | `snipara_mcp.auth.store_token` | دالة |
| `سنيبارا_مكب_اوث_لوجاوت_كلي` | `snipara_mcp.auth.logout_cli` | دالة |
| `سنيبارا_مكب_اوث_لوجين_كلي` | `snipara_mcp.auth.login_cli` | دالة |
| `سنيبارا_مكب_اوث_ينسور_توكين_دير` | `snipara_mcp.auth.ensure_token_dir` | دالة |
| `سنيبارا_مكب_جلب_سنيبارا_تولس` | `snipara_mcp.get_snipara_tools` | دالة |
| `سنيبارا_مكب_رلم_تولس_جلب_سنيبارا_تولس` | `snipara_mcp.rlm_tools.get_snipara_tools` | دالة |
| `سنيبارا_مكب_رلم_تولس_سنيبارا_كلينت` | `snipara_mcp.rlm_tools.SniparaClient` | دالة |
| `سنيبارا_مكب_رلم_تولس_سنيبارا_كلينت_أغلق` | `snipara_mcp.rlm_tools.SniparaClient.close` | دالة |
| `سنيبارا_مكب_رلم_تولس_سنيبارا_كلينت_استدعاء_تول` | `snipara_mcp.rlm_tools.SniparaClient.call_tool` | دالة |
| `سنيبارا_مكب_سيرفير_استدعاء_ابي` | `snipara_mcp.server.call_api` | دالة |
| `سنيبارا_مكب_سيرفير_استدعاء_تول` | `snipara_mcp.server.call_tool` | دالة |
| `سنيبارا_مكب_سيرفير_جلب_بروجيكت_سيتينجس` | `snipara_mcp.server.get_project_settings` | دالة |
| `سنيبارا_مكب_سيرفير_جلب_هيديرس` | `snipara_mcp.server.get_headers` | دالة |
| `سنيبارا_مكب_سيرفير_شغّل_سيرفير` | `snipara_mcp.server.run_server` | دالة |
| `سنيبارا_مكب_سيرفير_قائمة_تولس` | `snipara_mcp.server.list_tools` | دالة |
| `سنيبارا_مكب_سيرفير_مين` | `snipara_mcp.server.main` | دالة |
| `سنيبارا_مكب_سيرفير_ينسور_سيسيون_بوتستراب` | `snipara_mcp.server.ensure_session_bootstrap` | دالة |
| `سنيبارا_مكب_كلي_استدعاء_مكب_تول` | `snipara_mcp.cli.call_mcp_tool` | دالة |
| `سنيبارا_مكب_كلي_استدعاء_مكب_جسونربك` | `snipara_mcp.cli.call_mcp_jsonrpc` | دالة |
| `سنيبارا_مكب_كلي_اكتب_مكب_جسون` | `snipara_mcp.cli.write_mcp_json` | دالة |
| `سنيبارا_مكب_كلي_برينت_خطأ` | `snipara_mcp.cli.print_error` | دالة |
| `سنيبارا_مكب_كلي_برينت_ستيب` | `snipara_mcp.cli.print_step` | دالة |
| `سنيبارا_مكب_كلي_برينت_سوكسيس` | `snipara_mcp.cli.print_success` | دالة |
| `سنيبارا_مكب_كلي_برينت_هيدير` | `snipara_mcp.cli.print_header` | دالة |
| `سنيبارا_مكب_كلي_برينت_وارنينج` | `snipara_mcp.cli.print_warning` | دالة |
| `سنيبارا_مكب_كلي_بويلد_اوث_هيديرس` | `snipara_mcp.cli.build_auth_headers` | دالة |
| `سنيبارا_مكب_كلي_تزامن` | `snipara_mcp.cli.sync` | دالة |
| `سنيبارا_مكب_كلي_تولس_استدعاء` | `snipara_mcp.cli.tools_call` | دالة |
| `سنيبارا_مكب_كلي_تولس_قائمة` | `snipara_mcp.cli.tools_list` | دالة |
| `سنيبارا_مكب_كلي_تيست_كونيكتيون` | `snipara_mcp.cli.test_connection` | دالة |
| `سنيبارا_مكب_كلي_جلب_جيت_ريموت` | `snipara_mcp.cli.get_git_remote` | دالة |
| `سنيبارا_مكب_كلي_جينيرات_مكب_جسون` | `snipara_mcp.cli.generate_mcp_json` | دالة |
| `سنيبارا_مكب_كلي_حدّث_ينف_يكسامبل` | `snipara_mcp.cli.update_env_example` | دالة |
| `سنيبارا_مكب_كلي_حمّل_اوث_هيدير` | `snipara_mcp.cli.load_auth_header` | دالة |
| `سنيبارا_مكب_كلي_ديتيكت_بروجيكت_نوع` | `snipara_mcp.cli.detect_project_type` | دالة |
| `سنيبارا_مكب_كلي_ديكود_نتيجة_بيلود` | `snipara_mcp.cli.decode_result_payload` | دالة |
| `سنيبارا_مكب_كلي_ريسولف_بروجيكت_سلوج` | `snipara_mcp.cli.resolve_project_slug` | دالة |
| `سنيبارا_مكب_كلي_ريكال` | `snipara_mcp.cli.recall` | دالة |
| `سنيبارا_مكب_كلي_ريميمبير` | `snipara_mcp.cli.remember` | دالة |
| `سنيبارا_مكب_كلي_ستاتوس` | `snipara_mcp.cli.status` | دالة |
| `سنيبارا_مكب_كلي_ستاتوس_كلي` | `snipara_mcp.cli.status_cli` | دالة |
| `سنيبارا_مكب_كلي_سلوجيفي` | `snipara_mcp.cli.slugify` | دالة |
| `سنيبارا_مكب_كلي_فيرسيون` | `snipara_mcp.cli.version` | دالة |
| `سنيبارا_مكب_كلي_كولور` | `snipara_mcp.cli.color` | دالة |
| `سنيبارا_مكب_كلي_كولورس` | `snipara_mcp.cli.Colors` | دالة |
| `سنيبارا_مكب_كلي_كويري` | `snipara_mcp.cli.query` | دالة |
| `سنيبارا_مكب_كلي_كويري_اسينك` | `snipara_mcp.cli.query_async` | دالة |
| `سنيبارا_مكب_كلي_لوجاوت` | `snipara_mcp.cli.logout` | دالة |
| `سنيبارا_مكب_كلي_لوجاوت_كلي` | `snipara_mcp.cli.logout_cli` | دالة |
| `سنيبارا_مكب_كلي_لوجين` | `snipara_mcp.cli.login` | دالة |
| `سنيبارا_مكب_كلي_لوجين_كلي` | `snipara_mcp.cli.login_cli` | دالة |
| `سنيبارا_مكب_كلي_مين` | `snipara_mcp.cli.main` | دالة |
| `سنيبارا_مكب_كلي_وبلود` | `snipara_mcp.cli.upload` | دالة |
| `سنيبارا_مكب_كلي_وبلود_دوكومينت_اسينك` | `snipara_mcp.cli.upload_document_async` | دالة |
| `سنيبارا_مكب_كلي_ينيت` | `snipara_mcp.cli.init` | دالة |
| `سنيبارا_مكب_كلي_ينيت_كلي` | `snipara_mcp.cli.init_cli` | دالة |
| `سنيبارا_مكب_ميموري_عرض_ريكوير_ميموري_عرض` | `snipara_mcp.memory_view.require_memory_view` | دالة |
| `سنيبارا_مكب_اوث_افتراضي_API_URL` | `snipara_mcp.auth.DEFAULT_API_URL` | ثابت |
| `سنيبارا_مكب_رلم_تولس_TYPE_تشيكينج` | `snipara_mcp.rlm_tools.TYPE_CHECKING` | ثابت |
| `سنيبارا_مكب_رلم_تولس_افتراضي_API_URL` | `snipara_mcp.rlm_tools.DEFAULT_API_URL` | ثابت |
| `سنيبارا_مكب_سيرفير_API_KEY` | `snipara_mcp.server.API_KEY` | ثابت |
| `سنيبارا_مكب_سيرفير_API_URL` | `snipara_mcp.server.API_URL` | ثابت |
| `سنيبارا_مكب_سيرفير_FAST_كونتيكست_RETRY_MAX_توكينس` | `snipara_mcp.server.FAST_CONTEXT_RETRY_MAX_TOKENS` | ثابت |
| `سنيبارا_مكب_سيرفير_بروجيكت_ID` | `snipara_mcp.server.PROJECT_ID` | ثابت |
| `سنيبارا_مكب_سيرفير_سيتينجس_CACHE_TTL` | `snipara_mcp.server.SETTINGS_CACHE_TTL` | ثابت |
| `سنيبارا_مكب_سيرفير_كونتيكست_QUERY_FAST_RETRY_مهلة_ثوانٍ` | `snipara_mcp.server.CONTEXT_QUERY_FAST_RETRY_TIMEOUT_SECONDS` | ثابت |
| `سنيبارا_مكب_سيرفير_كونتيكست_QUERY_بريماري_مهلة_ثوانٍ` | `snipara_mcp.server.CONTEXT_QUERY_PRIMARY_TIMEOUT_SECONDS` | ثابت |
| `سنيبارا_مكب_سيرفير_كونتيكست_QUERY_مهلة_ريكوفيري` | `snipara_mcp.server.CONTEXT_QUERY_TIMEOUT_RECOVERY` | ثابت |
| `سنيبارا_مكب_سيرفير_يكسبيكتيد_بروجيكت_ارجومينت` | `snipara_mcp.server.EXPECTED_PROJECT_ARGUMENT` | ثابت |
| `سنيبارا_مكب_كلي_كولورس_BLUE` | `snipara_mcp.cli.Colors.BLUE` | ثابت |
| `سنيبارا_مكب_كلي_كولورس_BOLD` | `snipara_mcp.cli.Colors.BOLD` | ثابت |
| `سنيبارا_مكب_كلي_كولورس_DIM` | `snipara_mcp.cli.Colors.DIM` | ثابت |
| `سنيبارا_مكب_كلي_كولورس_END` | `snipara_mcp.cli.Colors.END` | ثابت |
| `سنيبارا_مكب_كلي_كولورس_GREEN` | `snipara_mcp.cli.Colors.GREEN` | ثابت |
| `سنيبارا_مكب_كلي_كولورس_RED` | `snipara_mcp.cli.Colors.RED` | ثابت |
| `سنيبارا_مكب_كلي_كولورس_يلو` | `snipara_mcp.cli.Colors.YELLOW` | ثابت |
