"""مولّد تلقائياً — مكتبة snipara_mcp لـ APL.

مكتبة snipara_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snipara_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNIPARA_MCP_FUNCS = {
    "سنيبارا_مكب_اوث_احذف_توكين": "snipara_mcp.auth.remove_token",
    "سنيبارا_مكب_اوث_امسح_كل_توكينس": "snipara_mcp.auth.clear_all_tokens",
    "سنيبارا_مكب_اوث_جلب_ابي_ورل": "snipara_mcp.auth.get_api_url",
    "سنيبارا_مكب_اوث_جلب_اوث_هيدير": "snipara_mcp.auth.get_auth_header",
    "سنيبارا_مكب_اوث_جلب_ستوريد_توكين": "snipara_mcp.auth.get_stored_token",
    "سنيبارا_مكب_اوث_حمّل_توكينس": "snipara_mcp.auth.load_tokens",
    "سنيبارا_مكب_اوث_ديفيك_فلو_لوجين": "snipara_mcp.auth.device_flow_login",
    "سنيبارا_مكب_اوث_ريفريش_اكسيس_توكين": "snipara_mcp.auth.refresh_access_token",
    "سنيبارا_مكب_اوث_ساف_توكينس": "snipara_mcp.auth.save_tokens",
    "سنيبارا_مكب_اوث_ستاتوس_كلي": "snipara_mcp.auth.status_cli",
    "سنيبارا_مكب_اوث_ستور_توكين": "snipara_mcp.auth.store_token",
    "سنيبارا_مكب_اوث_لوجاوت_كلي": "snipara_mcp.auth.logout_cli",
    "سنيبارا_مكب_اوث_لوجين_كلي": "snipara_mcp.auth.login_cli",
    "سنيبارا_مكب_اوث_ينسور_توكين_دير": "snipara_mcp.auth.ensure_token_dir",
    "سنيبارا_مكب_جلب_سنيبارا_تولس": "snipara_mcp.get_snipara_tools",
    "سنيبارا_مكب_رلم_تولس_جلب_سنيبارا_تولس": "snipara_mcp.rlm_tools.get_snipara_tools",
    "سنيبارا_مكب_رلم_تولس_سنيبارا_كلينت": "snipara_mcp.rlm_tools.SniparaClient",
    "سنيبارا_مكب_رلم_تولس_سنيبارا_كلينت_أغلق": "snipara_mcp.rlm_tools.SniparaClient.close",
    "سنيبارا_مكب_رلم_تولس_سنيبارا_كلينت_استدعاء_تول": "snipara_mcp.rlm_tools.SniparaClient.call_tool",
    "سنيبارا_مكب_سيرفير_استدعاء_ابي": "snipara_mcp.server.call_api",
    "سنيبارا_مكب_سيرفير_استدعاء_تول": "snipara_mcp.server.call_tool",
    "سنيبارا_مكب_سيرفير_جلب_بروجيكت_سيتينجس": "snipara_mcp.server.get_project_settings",
    "سنيبارا_مكب_سيرفير_جلب_هيديرس": "snipara_mcp.server.get_headers",
    "سنيبارا_مكب_سيرفير_شغّل_سيرفير": "snipara_mcp.server.run_server",
    "سنيبارا_مكب_سيرفير_قائمة_تولس": "snipara_mcp.server.list_tools",
    "سنيبارا_مكب_سيرفير_مين": "snipara_mcp.server.main",
    "سنيبارا_مكب_سيرفير_ينسور_سيسيون_بوتستراب": "snipara_mcp.server.ensure_session_bootstrap",
    "سنيبارا_مكب_كلي_استدعاء_مكب_تول": "snipara_mcp.cli.call_mcp_tool",
    "سنيبارا_مكب_كلي_استدعاء_مكب_جسونربك": "snipara_mcp.cli.call_mcp_jsonrpc",
    "سنيبارا_مكب_كلي_اكتب_مكب_جسون": "snipara_mcp.cli.write_mcp_json",
    "سنيبارا_مكب_كلي_برينت_خطأ": "snipara_mcp.cli.print_error",
    "سنيبارا_مكب_كلي_برينت_ستيب": "snipara_mcp.cli.print_step",
    "سنيبارا_مكب_كلي_برينت_سوكسيس": "snipara_mcp.cli.print_success",
    "سنيبارا_مكب_كلي_برينت_هيدير": "snipara_mcp.cli.print_header",
    "سنيبارا_مكب_كلي_برينت_وارنينج": "snipara_mcp.cli.print_warning",
    "سنيبارا_مكب_كلي_بويلد_اوث_هيديرس": "snipara_mcp.cli.build_auth_headers",
    "سنيبارا_مكب_كلي_تزامن": "snipara_mcp.cli.sync",
    "سنيبارا_مكب_كلي_تولس_استدعاء": "snipara_mcp.cli.tools_call",
    "سنيبارا_مكب_كلي_تولس_قائمة": "snipara_mcp.cli.tools_list",
    "سنيبارا_مكب_كلي_تيست_كونيكتيون": "snipara_mcp.cli.test_connection",
    "سنيبارا_مكب_كلي_جلب_جيت_ريموت": "snipara_mcp.cli.get_git_remote",
    "سنيبارا_مكب_كلي_جينيرات_مكب_جسون": "snipara_mcp.cli.generate_mcp_json",
    "سنيبارا_مكب_كلي_حدّث_ينف_يكسامبل": "snipara_mcp.cli.update_env_example",
    "سنيبارا_مكب_كلي_حمّل_اوث_هيدير": "snipara_mcp.cli.load_auth_header",
    "سنيبارا_مكب_كلي_ديتيكت_بروجيكت_نوع": "snipara_mcp.cli.detect_project_type",
    "سنيبارا_مكب_كلي_ديكود_نتيجة_بيلود": "snipara_mcp.cli.decode_result_payload",
    "سنيبارا_مكب_كلي_ريسولف_بروجيكت_سلوج": "snipara_mcp.cli.resolve_project_slug",
    "سنيبارا_مكب_كلي_ريكال": "snipara_mcp.cli.recall",
    "سنيبارا_مكب_كلي_ريميمبير": "snipara_mcp.cli.remember",
    "سنيبارا_مكب_كلي_ستاتوس": "snipara_mcp.cli.status",
    "سنيبارا_مكب_كلي_ستاتوس_كلي": "snipara_mcp.cli.status_cli",
    "سنيبارا_مكب_كلي_سلوجيفي": "snipara_mcp.cli.slugify",
    "سنيبارا_مكب_كلي_فيرسيون": "snipara_mcp.cli.version",
    "سنيبارا_مكب_كلي_كولور": "snipara_mcp.cli.color",
    "سنيبارا_مكب_كلي_كولورس": "snipara_mcp.cli.Colors",
    "سنيبارا_مكب_كلي_كويري": "snipara_mcp.cli.query",
    "سنيبارا_مكب_كلي_كويري_اسينك": "snipara_mcp.cli.query_async",
    "سنيبارا_مكب_كلي_لوجاوت": "snipara_mcp.cli.logout",
    "سنيبارا_مكب_كلي_لوجاوت_كلي": "snipara_mcp.cli.logout_cli",
    "سنيبارا_مكب_كلي_لوجين": "snipara_mcp.cli.login",
    "سنيبارا_مكب_كلي_لوجين_كلي": "snipara_mcp.cli.login_cli",
    "سنيبارا_مكب_كلي_مين": "snipara_mcp.cli.main",
    "سنيبارا_مكب_كلي_وبلود": "snipara_mcp.cli.upload",
    "سنيبارا_مكب_كلي_وبلود_دوكومينت_اسينك": "snipara_mcp.cli.upload_document_async",
    "سنيبارا_مكب_كلي_ينيت": "snipara_mcp.cli.init",
    "سنيبارا_مكب_كلي_ينيت_كلي": "snipara_mcp.cli.init_cli",
    "سنيبارا_مكب_ميموري_عرض_ريكوير_ميموري_عرض": "snipara_mcp.memory_view.require_memory_view",
}

SNIPARA_MCP_CONSTS = {
    "سنيبارا_مكب_اوث_افتراضي_API_URL": "snipara_mcp.auth.DEFAULT_API_URL",
    "سنيبارا_مكب_رلم_تولس_TYPE_تشيكينج": "snipara_mcp.rlm_tools.TYPE_CHECKING",
    "سنيبارا_مكب_رلم_تولس_افتراضي_API_URL": "snipara_mcp.rlm_tools.DEFAULT_API_URL",
    "سنيبارا_مكب_سيرفير_API_KEY": "snipara_mcp.server.API_KEY",
    "سنيبارا_مكب_سيرفير_API_URL": "snipara_mcp.server.API_URL",
    "سنيبارا_مكب_سيرفير_FAST_كونتيكست_RETRY_MAX_توكينس": "snipara_mcp.server.FAST_CONTEXT_RETRY_MAX_TOKENS",
    "سنيبارا_مكب_سيرفير_بروجيكت_ID": "snipara_mcp.server.PROJECT_ID",
    "سنيبارا_مكب_سيرفير_سيتينجس_CACHE_TTL": "snipara_mcp.server.SETTINGS_CACHE_TTL",
    "سنيبارا_مكب_سيرفير_كونتيكست_QUERY_FAST_RETRY_مهلة_ثوانٍ": "snipara_mcp.server.CONTEXT_QUERY_FAST_RETRY_TIMEOUT_SECONDS",
    "سنيبارا_مكب_سيرفير_كونتيكست_QUERY_بريماري_مهلة_ثوانٍ": "snipara_mcp.server.CONTEXT_QUERY_PRIMARY_TIMEOUT_SECONDS",
    "سنيبارا_مكب_سيرفير_كونتيكست_QUERY_مهلة_ريكوفيري": "snipara_mcp.server.CONTEXT_QUERY_TIMEOUT_RECOVERY",
    "سنيبارا_مكب_سيرفير_يكسبيكتيد_بروجيكت_ارجومينت": "snipara_mcp.server.EXPECTED_PROJECT_ARGUMENT",
    "سنيبارا_مكب_كلي_كولورس_BLUE": "snipara_mcp.cli.Colors.BLUE",
    "سنيبارا_مكب_كلي_كولورس_BOLD": "snipara_mcp.cli.Colors.BOLD",
    "سنيبارا_مكب_كلي_كولورس_DIM": "snipara_mcp.cli.Colors.DIM",
    "سنيبارا_مكب_كلي_كولورس_END": "snipara_mcp.cli.Colors.END",
    "سنيبارا_مكب_كلي_كولورس_GREEN": "snipara_mcp.cli.Colors.GREEN",
    "سنيبارا_مكب_كلي_كولورس_RED": "snipara_mcp.cli.Colors.RED",
    "سنيبارا_مكب_كلي_كولورس_يلو": "snipara_mcp.cli.Colors.YELLOW",
}

IMPORT_MODULES = ['snipara_mcp', 'snipara_mcp.auth', 'snipara_mcp.cli', 'snipara_mcp.memory_view', 'snipara_mcp.rlm_tools', 'snipara_mcp.server']
IMPORT_CHECK = r"(?<![\w.])(?:snipara_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNIPARA_MCP_HELP = [
    "# snipara_mcp - مكتبة snipara_mcp للغة APL",
]

_SNIPARA_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snipara_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNIPARA_MCP_CONSTS:
        return SNIPARA_MCP_CONSTS[word]
    if word in SNIPARA_MCP_FUNCS:
        return SNIPARA_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNIPARA_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNIPARA_MCP_TOKEN.sub(_snipara_mcp_replace, text)
