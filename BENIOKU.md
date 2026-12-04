# e-Tebligat Panel

The accountant (müşavir) logs in with their own GİB (Turkish Revenue Administration) account, and the panel lists the electronic notifications (e-tebligat) of all clients who have granted sub-user authorization on a single screen. It runs only on this computer (127.0.0.1:8765).

## Running
Double-click `baslat.bat`. The panel opens in the browser. To close it, close the black console window.

Requirements: Python 3.10+, `openpyxl` (for Excel), `pywin32` (to remember the password), `pypdf` (for bulk printing).

**Demo mode:** `demo-baslat.bat` opens the panel with fake data (http://127.0.0.1:8766). It does not connect to the real GİB and does not touch the `veri/` folder. Its data lives in the `veri-demo/` and `indirilen-demo/` folders. Any credentials are accepted at login. `demo-baslat.bat --sifirla` regenerates the data from scratch.
On a new computer, run this once: `pip install -r requirements.txt`

The `veri/` and `indirilen-tebligatlar/` folders are created automatically on the first run. These folders are not included in the package because they contain client data.

## Usage
1. **GİB'e giriş yap** (Log in to GİB): enter the user code, password and verification code. If GİB requests an SMS, the code is asked for.
   - Optional: if the fields are left empty, the `GIB_KULLANICI_KODU` and `GIB_SIFRE` environment variables are used (see `.env.example`).
   - If "Hatırla" (Remember) is selected, the password is stored encrypted with Windows DPAPI. On subsequent logins only the verification code is entered.
2. **Tümünü tara** (Scan all): first your own account, then each client that has granted authorization is scanned in turn (switch to client → list → switch back).
3. The **Hesaplar** (Accounts) table shows the last check of each account.
   - Accounts that returned an error, have never been scanned, or have not been checked for more than 3 days appear in red/orange.
4. The **Tebligatlar** (Notifications) table has two dates:
   - Notification date (tebliğ tarihi): GİB's own record.
   - Estimated deadline: calculated based on the document type, for guidance only.
5. **PDF**:
   - An opened notification has a "PDF indir" (Download PDF) button.
   - An unread notification has a "Zarfı aç…" (Open envelope…) button. This opens the envelope; your confirmation is requested.
   - Files are saved under `indirilen-tebligatlar/<VKN_unvan>/`. The signed original package is kept next to it as `.p7s`.
   - Attachments are downloaded together with the main document (`…_ek1_<ad>.pdf`). In the "Belgeler" (Documents) box of the detail panel, the main document and each attachment open separately. The "İndirildi · N ek" (Downloaded · N attachments) label in the table shows that the document is on this computer.
   - **Bulk actions**: select documents with the checkboxes in the table (the checkbox in the header selects everything in the list). From the selection bar:
     - **İndir (ZIP)** (Download ZIP): missing documents are downloaded from GİB, then all of them are delivered with their attachments in a single ZIP. Each client is in its own folder.
     - **Yazdır** (Print): documents are merged with their attachments into a single PDF. When opened, the print dialog appears (requires `pypdf`).
     - **İncelendi işaretle** (Mark as reviewed): the office tracking status of the selected items.
   - Bulk actions **do not open envelopes**: documents that have not been opened in GİB are skipped and listed in the result. Download these one by one with "GİB'de zarfı aç" (Open envelope in GİB).
6. **Excel**: exports all notifications and the check status.
7. **Notifications**: after each scan, a notification is sent if there are new e-tebligat items. Items whose deadline is approaching (default 3 days) are reminded once a day.
   - **Windows notification**: on by default, includes client names.
   - **E-mail (SMTP)**: Gmail requires an "app password".
   - **Telegram**: requires a bot token from @BotFather and a chat ID.
   - By default **only counts** are sent to e-mail and Telegram. Client names are added only if explicitly selected in the settings.
   - Document content, document numbers and tax IDs (VKN) are never sent to any channel.
   - The SMTP password and Telegram token are stored encrypted with DPAPI in `veri/bildirim.bin`.

## Screen (design: Google Stitch)
- **Top bar**: GİB session, time of the last successful check, "Tüm hesapları kontrol et" (Check all accounts).
- **Coverage bar**: "N/M hesap kontrol edildi" (N/M accounts checked). If some accounts could not be checked, a warning strip appears. A missing check does not mean "no notifications".
- **Four cards**: Urgent action (expiring within 7 days), New document, Check error, Not reviewed.
- **Tabs**:
  - Priority: documents whose deadline is approaching, that are new, or whose notification date has not been set yet.
  - All notifications.
  - Accounts.
- **"İncele"** (Review) opens the detail panel from the right. The panel shows the following separately:
  - Estimated deadline.
  - Status in GİB: opened / not opened.
  - Office tracking status: Yeni (New) / İncelenmedi (Not reviewed) / İncelendi (Reviewed).
- The **"İncelendi" (Reviewed) mark** is kept only in the panel; it does not change the read status in GİB.
- Design sources are in the `tasarim/` folder:
  - The Stitch prompt and design system.
  - A backup of the old screen.

## Security
- Client passwords are neither used nor stored.
- Captchas are not solved automatically.
- Scanning does not open envelopes and does not change the read status in GİB.
- Data is kept in the `veri/` folder (`tebligat.db`, `kasa.bin`). Do not share this folder.

## Files
| File | Contents |
|---|---|
| `gib.py` | GİB endpoints |
| `depo.py` | SQLite store |
| `sureler.py` | Date and deadline calculation |
| `cms.py` | Extracting PDFs from the signed package |
| `kasa.py` | Password storage with DPAPI |
| `bildirim.py` | Windows / e-mail / Telegram notifications |
| `app.py` | Local server, bulk download (ZIP) and printing |
| `demo.py` | Demo mode with fake data |
| `static/index.html` | Panel screen |
