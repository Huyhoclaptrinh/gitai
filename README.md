# gitai 🤖

> **EN** Free Git assistant — understands plain language, no syntax needed.  
> **VI** Trợ lý Git miễn phí — hiểu lệnh thường ngày, không cần nhớ cú pháp.

---

## 🌟 What is gitai? / gitai là gì?

| 🇺🇸 English | 🇻🇳 Tiếng Việt |
|---|---|
| Tired of memorizing tricky Git commands? Scared of merge conflicts? **gitai** is a smart assistant that lives in your terminal. Just talk to it in plain English or Vietnamese — it handles the hard Git stuff for you. | Chán phải nhớ lệnh Git phức tạp? Sợ xung đột merge? **gitai** là trợ lý thông minh ngay trong terminal của bạn. Chỉ cần nói chuyện bình thường bằng tiếng Anh hoặc tiếng Việt — nó sẽ lo phần Git khó cho bạn. |

---

## 📥 Step 1: Install Python / Bước 1: Cài Python

| 🇺🇸 English | 🇻🇳 Tiếng Việt |
|---|---|
| If you are a Designer, Data Analyst, or beginner, you might not have Python yet. No worries — it's quick to set up! | Nếu bạn là Designer, Data Analyst, hoặc người mới bắt đầu, có thể bạn chưa cài Python. Đừng lo — cài rất nhanh thôi! |

### 🪟 Windows

| 🇺🇸 English | 🇻🇳 Tiếng Việt |
|---|---|
| 1. Go to [python.org](https://www.python.org/downloads/) and download the latest installer. | 1. Vào [python.org](https://www.python.org/downloads/) và tải bộ cài mới nhất. |
| 2. ⚠️ **CRITICAL:** When the installer opens, look at the very bottom — check **"Add Python.exe to PATH"**. If you skip this, gitai will not work! | 2. ⚠️ **QUAN TRỌNG:** Khi cửa sổ cài đặt mở ra, nhìn xuống cuối màn hình — tích vào ô **"Add Python.exe to PATH"**. Nếu bỏ qua bước này, gitai sẽ không chạy được! |
| 3. Click "Install Now". | 3. Nhấn "Install Now". |

### 🍎 macOS

| 🇺🇸 English | 🇻🇳 Tiếng Việt |
|---|---|
| Mac often ships with Python already. To be safe, download the installer from [python.org/downloads/macos](https://www.python.org/downloads/macos/) and run it — just click "Continue" until it finishes. | Mac thường đã có sẵn Python. Để chắc chắn, tải bộ cài từ [python.org/downloads/macos](https://www.python.org/downloads/macos/) và chạy lên — nhấn "Continue" cho đến khi xong. |

---

## 🚀 Step 2: Install gitai / Bước 2: Cài gitai

| 🇺🇸 English | 🇻🇳 Tiếng Việt |
|---|---|
| Open your Terminal (Mac) or Command Prompt (Windows) and run the commands below. | Mở Terminal (Mac) hoặc Command Prompt (Windows) và chạy các lệnh sau. |

### 🪟 Windows

```bash
git clone https://github.com/Huyhoclaptrinh/gitai
cd gitai
pip install -e .
```

### 🍎 macOS

| 🇺🇸 English | 🇻🇳 Tiếng Việt |
|---|---|
| macOS uses `pipx` to install tools safely — it keeps things clean and isolated. | macOS dùng `pipx` để cài công cụ an toàn — giúp giữ hệ thống gọn gàng và tránh xung đột. |

```bash
# Step 1 — Install pipx / Bước 1 — Cài pipx
brew install pipx
pipx ensurepath

# Step 2 — Restart your terminal, then run / Bước 2 — Khởi động lại terminal, sau đó chạy:
git clone https://github.com/Huyhoclaptrinh/gitai
cd gitai
pipx install -e .
```

> ✅ **Done! / Xong rồi!**  
> EN: You can now type `gitai` from any folder on your computer.  
> VI: Bạn có thể gõ `gitai` từ bất kỳ thư mục nào trên máy.

---

## 🔑 Step 3: First Run / Bước 3: Lần chạy đầu tiên

| 🇺🇸 English | 🇻🇳 Tiếng Việt |
|---|---|
| Navigate to any project folder and type: | Vào bất kỳ thư mục dự án nào và gõ: |

```bash
gitai
```

| 🇺🇸 English | 🇻🇳 Tiếng Việt |
|---|---|
| 1. It will ask whether you prefer English or Tiếng Việt. | 1. Nó sẽ hỏi bạn muốn dùng tiếng Anh hay tiếng Việt. |
| 2. It will ask for a **free Groq API Key**. Just follow the link it provides, log in, click "Create Key", and paste the key back into the terminal. You only need to do this once! | 2. Nó sẽ yêu cầu một **Groq API Key miễn phí**. Chỉ cần làm theo đường link nó đưa, đăng nhập, nhấn "Create Key", rồi dán key vào terminal. Bạn chỉ cần làm bước này một lần duy nhất! |

---

## 💡 How to use / Cách dùng

| 🇺🇸 English | 🇻🇳 Tiếng Việt |
|---|---|
| Whenever you need to do something with Git, just type `gitai`. It will ask: **"🤖 What would you like to do?"** — and you can reply in plain language. | Mỗi khi cần làm gì đó với Git, chỉ cần gõ `gitai`. Nó sẽ hỏi: **"🤖 Bạn muốn làm gì?"** — và bạn trả lời bằng ngôn ngữ thường ngày. |

**Examples / Ví dụ:**

| 🇺🇸 You can say... | 🇻🇳 Bạn có thể nói... |
|---|---|
| *"Save all my work and commit with message 'updated homepage'"* | *"Lưu toàn bộ công việc và commit với nội dung 'cập nhật trang chủ'"* |
| *"I accidentally deleted a file, help me get it back!"* | *"Tôi lỡ xóa một file, giúp tôi lấy lại nó!"* |
| *"Squash my last 3 commits into one"* | *"Gộp 3 commit gần nhất của tôi thành một"* |

| 🇺🇸 English | 🇻🇳 Tiếng Việt |
|---|---|
| gitai will explain what it plans to do and wait for you to confirm with **"y"**. You can also argue with it — for example: *"No, change the message to 'fixed bug' instead"* — and it will adjust. | gitai sẽ giải thích những gì nó định làm và chờ bạn xác nhận bằng **"y"**. Bạn cũng có thể phản bác — ví dụ: *"Không, đổi nội dung thành 'sửa lỗi' đi"* — và nó sẽ điều chỉnh theo. |

---

> 💾 **Config note / Ghi chú cài đặt:**  
> EN: Settings are saved at `~/.gitai/config.json`. Delete this file to reset your language or API key.  
> VI: Cài đặt được lưu tại `~/.gitai/config.json`. Xóa file này nếu bạn muốn đặt lại ngôn ngữ hoặc API key.