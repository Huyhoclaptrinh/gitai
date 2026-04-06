STRINGS = {
    "vi": {
        # Onboarding
        "welcome_title": "Chào mừng đến với gitai! 👋",
        "welcome_subtitle": "Trợ lý Git miễn phí — hiểu lệnh thường ngày, không cần nhớ cú pháp.",
        "first_run_notice": "Có vẻ đây là lần đầu bạn dùng. Chỉ cần 2 bước nhỏ thôi!",

        "step_lang": "Bước 1/2 — Chọn ngôn ngữ",
        "lang_choice": "Bạn muốn dùng ngôn ngữ nào?",
        "lang_vi": "Tiếng Việt",
        "lang_en": "English",

        "step_key": "Bước 2/2 — Kết nối AI",
        "groq_explain": (
            "gitai dùng Groq để hiểu lệnh của bạn.\n"
            "✅ Hoàn toàn miễn phí — không cần thẻ tín dụng!\n"
        ),
        "groq_link": "👉 Lấy key miễn phí tại: https://console.groq.com/keys",
        "groq_steps": (
            "Hướng dẫn nhanh:\n"
            "  1. Mở link trên → Đăng ký / Đăng nhập\n"
            "  2. Nhấn 'Create API Key'\n"
            "  3. Copy và dán vào đây\n"
        ),
        "key_prompt": "Nhập API key của bạn: ",
        "key_validating": "⏳ Đang kiểm tra key...",
        "key_valid": "✅ Key hợp lệ! Đã lưu cấu hình.",
        "key_invalid": "❌ Key không hợp lệ. Bạn có muốn thử lại không? (y/n): ",
        "key_retry": "Nhập lại API key: ",

        "setup_done": (
            "\n🎉 Xong rồi! Từ giờ bạn chỉ cần:\n"
            "  1. cd vào bất kỳ repo Git nào\n"
            "  2. Gõ:  gitai\n"
            "\nThử ngay không?"
        ),
        "try_now": "Thử ngay (y/n): ",

        # General errors
        "not_git_repo": (
            "⚠️  Thư mục này chưa phải Git repo.\n"
            "Gợi ý: cd vào đúng thư mục dự án của bạn rồi thử lại nhé!"
        ),
        "git_not_installed": (
            "❌ Máy bạn chưa cài Git.\n"
            "Tải tại: https://git-scm.com/downloads"
        ),
        "no_config": (
            "⚙️  Chưa tìm thấy cấu hình.\n"
            "Chạy lại gitai để thiết lập lần đầu nhé!"
        ),
        "setup_cancelled": "Đã huỷ. Chạy lại gitai bất cứ lúc nào để thiết lập nhé!",
        "user_prompt": "🤖 Bạn muốn làm gì? ",
        "ai_thinking": "⏳ Đang suy nghĩ...",
        "ai_suggest": "💡 Gợi ý:",
        "confirm_exec": "Chạy lệnh này không? (y/n, hoặc gõ thắc mắc/yêu cầu thay đổi): ",
        "executing": "🚀 Đang thực thi...",
        "no_command": "❌ Không tạo được lệnh phù hợp. Hãy thử mô tả kỹ hơn nhé!",
        "error_occurred": "⚠️ Có lỗi xảy ra trong quá trình chạy lệnh.",
        "analyzing_error": "🔍 Đang phân tích lỗi...",
        "fix_suggest": "🛠 Gợi ý sửa lỗi:",
        "confirm_fix": "Chạy bản vá lỗi này không? (y/n): ",
        "fix_aborted": "Đã huỷ tự động sửa lỗi.",
    },

    "en": {
        "welcome_title": "Welcome to gitai! 👋",
        "welcome_subtitle": "Your free Git assistant — understands plain language, no syntax needed.",
        "first_run_notice": "Looks like it's your first time. Just 2 quick steps!",

        "step_lang": "Step 1/2 — Choose language",
        "lang_choice": "Which language do you prefer?",
        "lang_vi": "Tiếng Việt",
        "lang_en": "English",

        "step_key": "Step 2/2 — Connect AI",
        "groq_explain": (
            "gitai uses Groq to understand your commands.\n"
            "✅ Completely free — no credit card needed!\n"
        ),
        "groq_link": "👉 Get your free key at: https://console.groq.com/keys",
        "groq_steps": (
            "Quick steps:\n"
            "  1. Open the link above → Sign up / Log in\n"
            "  2. Click 'Create API Key'\n"
            "  3. Copy and paste it here\n"
        ),
        "key_prompt": "Enter your API key: ",
        "key_validating": "⏳ Validating key...",
        "key_valid": "✅ Key is valid! Config saved.",
        "key_invalid": "❌ Invalid key. Want to try again? (y/n): ",
        "key_retry": "Enter API key again: ",

        "setup_done": (
            "\n🎉 All set! From now on, just:\n"
            "  1. cd into any Git repo\n"
            "  2. Type:  gitai\n"
            "\nWant to try it now?"
        ),
        "try_now": "Try now (y/n): ",

        "not_git_repo": (
            "⚠️  This folder is not a Git repo.\n"
            "Tip: cd into your project folder and try again!"
        ),
        "git_not_installed": (
            "❌ Git is not installed on your machine.\n"
            "Download at: https://git-scm.com/downloads"
        ),
        "no_config": (
            "⚙️  No config found.\n"
            "Run gitai again to complete setup!"
        ),
        "setup_cancelled": "Cancelled. Run gitai anytime to set up!",
        "user_prompt": "🤖 What would you like to do? ",
        "ai_thinking": "⏳ Thinking...",
        "ai_suggest": "💡 Suggestion:",
        "confirm_exec": "Execute this command? (y/n, or type your feedback/questions): ",
        "executing": "🚀 Executing...",
        "no_command": "❌ I couldn't generate a valid command. Please be more specific!",
        "error_occurred": "⚠️ An error occurred while executing.",
        "analyzing_error": "🔍 Analyzing the error...",
        "fix_suggest": "🛠 Auto-Fix Suggestion:",
        "confirm_fix": "Execute this fix? (y/n): ",
        "fix_aborted": "Auto-fix aborted.",
    },
}

def t(key: str, lang: str = "en") -> str:
    return STRINGS.get(lang, STRINGS["en"]).get(key, key)
