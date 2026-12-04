# e-Tebligat Takibi

> 🇹🇷 **Türkçe sürüm:** Bu projenin Türkçe belgeli hâli [Releases → Türkçe sürüm](https://github.com/VMG-Emjan/erp-e-tebligat-takibi/releases/tag/turkce) altında. *(A Turkish-language edition is available under Releases.)*

A Python panel that runs only on the local computer (127.0.0.1) and lists the electronic notifications (e-tebligat) in the GİB (Turkish Revenue Administration) Digital Tax Office on a single screen.

- The accountant (müşavir) logs in with their own account; the notifications of every taxpayer (mükellef) who has granted sub-user authorization are scanned in turn.
- An estimated deadline is calculated based on the document type, PDFs/attachments are downloaded, bulk ZIP export and printing are available, and data can be exported to Excel.
- Windows / e-mail / Telegram notifications (by default only counts are sent to remote channels).
- Captchas are not solved automatically and scanning does not open envelopes; passwords are stored encrypted with Windows DPAPI.

## Running
```
pip install -r requirements.txt
python demo.py      # demo mode with fake data (does not connect to GİB)
python app.py       # real panel
```
If requested, login credentials are read from environment variables (`.env.example`).

Detailed usage: [BENIOKU.md](BENIOKU.md). All company names and tax IDs (VKN) in the demo data are fictitious.
