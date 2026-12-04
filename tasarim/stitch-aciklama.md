The **e-Tebligat Takibi** corporate desktop management panel for Certified Public Accountants (Serbest Muhasebeci Mali Müşavirler, SMMM) has been designed successfully.

### Key Design and Functional Decisions:
1. **Header and Session Status:** 
   - The “e-Tebligat Takibi” brand area and an active GİB integration indicator.
   - User session information (registration no: 00/00000, fictitious) and the timestamp of the last successful check (`01 Ocak 2026, 08:35`).
   - A petrol green (`#0B5F69`) “Tüm hesapları kontrol et” (Check all accounts) button plus the quick actions “Bildirimler (3)” (Notifications), “Excel'e aktar” (Export to Excel) and “Çıkış” (Log out).

2. **Coverage Indicator Bar (46/48):**
   - A yellow warning strip that clearly states the connection/authorization error on 2 taxpayer accounts and emphasizes that missing coverage does not mean "0 notifications", with a “Hatalı 2 hesabı yeniden dene” (Retry the 2 failed accounts) action.

3. **4 KPI Summary Cards:**
   - **Acil İşlem (Urgent Action) (7):** Notifications whose statutory deadline expires within the next 3 days (red accent).
   - **Yeni Belge (New Document) (12):** e-Tebligat items received in the last 24 hours (blue accent).
   - **Kontrol Hatası (Check Error) (2):** Accounts that need a password/authorization renewal (amber accent).
   - **İncelenmemiş (Not Reviewed) (34):** Records not yet opened by the office team (neutral gray accent).

4. **Priority Notifications Table:**
   - Tabbed navigation (*Öncelikli (7)* (Priority), *Tüm tebligatlar (46)* (All notifications), *Hesaplar (48)* (Accounts)).
   - Search and filter bar (sending institution, document type, GİB status, tracking status).
   - Readable two-line cells (Company name + tax ID (VKN), Document type + Document no, Notification date + automatic receipt note).
   - Instead of painting the entire row red, urgent rows are highlighted unobtrusively with a left-edge accent (`border-l-4 border-red-500`).
   - Since not every document can have a calculable statutory deadline, "Hesaplanamadı / Bilgi amaçlı" (Could not be calculated / For information only) labels are included.

5. **Review Detail Drawer (Flyout Drawer):**
   - For the selected payment order, the GİB opening status is separated from the office tracking status.
   - “Belgeyi görüntüle” (View document), “PDF indir” (Download PDF), “GİB'de zarfı aç” (Open envelope in GİB) and the primary “İncelendi olarak işaretle” (Mark as reviewed) actions were added.

6. **Statutory Deadline Disclaimer:**
   - At the bottom there is a formal legal notice reminding users of the provisions of the Tax Procedure Law (VUK) and the Notification Law (Tebligat Kanunu).
