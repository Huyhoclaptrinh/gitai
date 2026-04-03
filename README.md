# gitai 🤖

**VI** | Trợ lý Git miễn phí — hiểu lệnh thường ngày, không cần nhớ cú pháp.  
**EN** | Free Git assistant — understands plain language, no syntax needed.

-----

## Yêu cầu / Requirements

|            |                                                |
|------------|------------------------------------------------|
|Python      |3.9+                                            |
|Git         |Đã cài trên máy / Installed on your machine     |
|Groq API Key|Miễn phí tại / Free at: https://console.groq.com|

-----

## Cài đặt / Setup

### Windows / Linux

```bash
git clone https://github.com/Huyhoclaptrinh/gitai
cd gitai
pip install -e .
```

-----

### macOS (khuyến nghị dùng venv / recommended)

macOS từ phiên bản Ventura trở đi giới hạn việc cài package Python trực tiếp vào hệ thống.  
Dùng **virtual environment (venv)** để tránh lỗi và giữ máy sạch sẽ.

macOS (Ventura and later) restricts installing Python packages system-wide.  
Use a **virtual environment (venv)** to avoid errors and keep your system clean.

```bash
git clone https://github.com/Huyhoclaptrinh/gitai
cd gitai

# Tạo venv / Create venv
python3 -m venv venv

# Kích hoạt venv / Activate venv
source venv/bin/activate

# Cài gitai / Install gitai
pip install -e .
```

> ⚠️ **Lưu ý / Note:**  
> Mỗi lần mở terminal mới, cần kích hoạt lại venv trước khi dùng `gitai`:  
> Every time you open a new terminal, activate venv first:
> 
> ```bash
> source /đường-dẫn-tới-gitai/venv/bin/activate
> # ví dụ / example:
> source ~/projects/gitai/venv/bin/activate
> ```
> 
> Hoặc thêm dòng trên vào `~/.zshrc` để tự động kích hoạt.  
> Or add the line above to `~/.zshrc` to activate automatically.

-----

## Lần đầu chạy / First run

```bash
gitai
```

gitai sẽ hỏi ngôn ngữ và hướng dẫn lấy API key miễn phí từ Groq.  
Chỉ cần thiết lập **1 lần duy nhất**.

gitai will ask for your language preference and guide you to get a free Groq API key.  
Only needs to be set up **once**.

-----

## Cách dùng / Usage

```bash
# cd vào repo bất kỳ / cd into any repo
cd your-project

# Khởi động / Start
gitai
```

-----

## Cấu hình được lưu ở / Config is saved at

```
~/.gitai/config.json
```

Xoá file này để thiết lập lại từ đầu.  
Delete this file to reset and run setup again.
