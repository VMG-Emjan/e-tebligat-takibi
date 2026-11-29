---
name: e-Tebligat Takibi
colors:
  surface: '#f8f9ff'
  surface-dim: '#cbdbf5'
  surface-bright: '#f8f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#eff4ff'
  surface-container: '#e5eeff'
  surface-container-high: '#dce9ff'
  surface-container-highest: '#d3e4fe'
  on-surface: '#0b1c30'
  on-surface-variant: '#3f484a'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#6f797a'
  outline-variant: '#bfc8ca'
  surface-tint: '#1b6872'
  primary: '#00464e'
  on-primary: '#ffffff'
  primary-container: '#0b5f69'
  on-primary-container: '#92d7e2'
  inverse-primary: '#8dd1dd'
  secondary: '#38656d'
  on-secondary: '#ffffff'
  secondary-container: '#b9e8f0'
  on-secondary-container: '#3c6971'
  tertiary: '#003796'
  on-tertiary: '#ffffff'
  tertiary-container: '#004bc8'
  on-tertiary-container: '#bbcaff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#a9eef9'
  primary-fixed-dim: '#8dd1dd'
  on-primary-fixed: '#001f24'
  on-primary-fixed-variant: '#004f57'
  secondary-fixed: '#bcebf3'
  secondary-fixed-dim: '#a0ced7'
  on-secondary-fixed: '#001f24'
  on-secondary-fixed-variant: '#1e4d54'
  tertiary-fixed: '#dbe1ff'
  tertiary-fixed-dim: '#b4c5ff'
  on-tertiary-fixed: '#00174b'
  on-tertiary-fixed-variant: '#003ea8'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  headline-xl:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '600'
    lineHeight: 28px
    letterSpacing: -0.015em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 26px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 24px
    letterSpacing: -0.01em
  title-sm:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: '600'
    lineHeight: 20px
  body-default:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
  body-medium:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 18px
  body-dense:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
  body-dense-medium:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
  label-sm:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '600'
    lineHeight: 14px
    letterSpacing: 0.03em
  label-numeric:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.01em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  gutter: 1rem
  gutter-sm: 0.5rem
  gutter-lg: 1.5rem
  margin: 1.5rem
  margin-mobile: 1rem
  space-2xs: 0.125rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 0.75rem
  space-lg: 1rem
  space-xl: 1.5rem
  space-2xl: 2rem
---

## Brand & Style

The design system establishes a high-performance, precision-engineered SaaS interface dedicated to Turkish Certified Public Accountants (Serbest Muhasebeci Mali Müşavirler - SMMM) and corporate tax compliance teams. The operational stakes are critical: statutory deadlines, tax dispute windows, and legal notifications demand zero cognitive friction and zero ambiguity.

### Design Movement & Core Philosophy
The aesthetic follows **Modern Functional Enterprise Minimalism**. It relies on crisp structural hierarchy, high-density tabular presentation, and subtle low-contrast delineation over decorative embellishment. The UI projects authority, stability, and surgical administrative clarity.

### Emotional Target
- **Absolute Composure & Trust:** Instills immediate confidence that no legal notification (e-Tebligat) or deadline has been missed.
- **Cognitive Clarity Under Load:** Reduces fatigue during long sessions involving hundreds of client company accounts, dense ledger grids, and nested data trees.
- **Administrative Rigor:** Elevates statutory compliance into an organized, trackable, and verifiable workflow.

## Colors

The palette balances institutional gravitas with actionable visual ergonomics. High contrast ratios ensure full compliance with accessibility standards (WCAG AAA for text, AA for functional controls) across dense data tables.

### Primary & Functional Accents
- **Primary Teal (`#0B5F69`):** The operational core. Used for active navigation tabs, interactive primary buttons, row selections, and high-priority filters.
- **Deep Marine Teal (`#073D44`):** Secondary depth anchor. Applied to sidebar navigation backgrounds, data table header borders, top-level headings, and deep structural surfaces.
- **Interactive Blue (`#2563EB`):** Tertiary indicator reserved for legal document links, technical identifiers, and informative notifications.

### Neutral & Surface Hierarchy
- **Canvas Base (`#F8FAFC`):** Crisp, cool off-white background minimizing eye strain compared to pure `#FFFFFF`.
- **Surface Elevation (`#FFFFFF`):** High-clarity white for cards, data grids, modal dialogs, and slide-out detail panels.
- **Sub-surface / Grouping (`#F1F5F9`):** Neutral slate fill for table headers, inactive tabs, and segmented switch containers.
- **Borders & Dividers (`#E2E8F0`):** Single-pixel structure definition to separate data rows, form controls, and layout columns without visual clutter.

### Semantic Status Tints
Statuses utilize calibrated text shades over muted 10% opacity tinted backgrounds to prevent eye fatigue while preserving scannability:
- **Critical / Süresi Geçmiş (`#DC2626` text, `#FEF2F2` surface):** Imminent statutory deadlines, overdue notices, critical delivery failures.
- **Warning / Yaklaşan Süre (`#D97706` text, `#FFFBEB` surface):** Notifications expiring within 1–5 days, pending client approvals.
- **Success / Okundu & Arşivlendi (`#059669` text, `#ECFDF5` surface):** Validated e-Tebligat downloads, confirmed legal service receipts.
- **Info / İnceleniyor (`#2563EB` text, `#EFF6FF` surface):** In-review items, asynchronous bulk sync processes.
- **Neutral / Taslak (`#64748B` text, `#F8FAFC` surface):** Passive logs, read metadata, archived reference rows.

## Typography

Typography prioritizes legibility, compact line heights, and clean numeric rendering for dense Turkish accounting data. Font fallback stacks must prioritize clean system UI rendering (`Segoe UI`, `-apple-system`, `BlinkMacSystemFont`, `sans-serif`) while utilizing `Inter` as the primary web font asset.

### Typographic Rules & Numerical Handling
- **Tabular Numerals (`tnum`):** All financial figures, tax identification numbers (VKN / TCKN), dates (`GG.AA.YYYY`), and reference codes must enforce `font-feature-settings: "tnum" 1` to guarantee vertical column alignment across rows.
- **Turkish Character Support:** Special consideration is given to dotted and dotless "I" (`İ`/`i`, `I`/`ı`), soft "G" (`Ğ`/`ğ`), and cedillas (`Ş`/`ş`, `Ç`/`ç`). All uppercase transforms must respect Turkish locale rules (`tr-TR`).
- **Data Density Scale:** The standard enterprise reading scale defaults to `13px` (`body-default`), dropping to `12px` (`body-dense`) within grid cells and compact summary panels. Uppercase labels (`label-sm`) carry subtle letter-spacing for scannability on badge metadata.

## Layout & Spacing

The layout is structured around an ultra-efficient enterprise layout system with a fixed collapsable sidebar (64px icon-only, 240px expanded) and a responsive fluid canvas.

### Layout Rhythm
- **Base Grid:** Built on a tight 4px baseline sub-grid (`space-xs: 4px`, `space-sm: 8px`, `space-md: 12px`, `space-lg: 16px`).
- **Content Panes:** Fluid desktop container with a minimum canvas width of `1280px` for optimal 8-to-12-column table visibility without immediate horizontal clipping.
- **Data Table Density:** Row height standards:
  - *Standard:* 40px row height, 12px horizontal cell padding.
  - *Compact (Power View):* 32px row height, 8px horizontal cell padding.

### Breakpoints & Adaptability
- **Desktop (≥ 1280px):** Permanent left sidebar, contextual top toolbar with multi-filter chips, and full data grid with fixed action columns.
- **Tablet / Small Laptop (1024px – 1279px):** Auto-collapsing sidebar to icon strip (64px), horizontal scroll enabled for secondary metadata columns with sticky first column (VKN/Client Name).
- **Mobile (< 1024px):** Slide-over navigation drawer, transformed card-based notification summaries replacing dense grids, floating bottom-sheet filter controls.

## Elevation & Depth

To avoid visual noise across information-heavy data tables, this design system replaces pronounced shadows with crisp 1px borders and subtle tonal layering.

### Surface Hierarchy
1. **Canvas Level (Ground):** `#F8FAFC` base application background.
2. **Structural Panes (Level 1):** `#FFFFFF` cards, data sheets, and toolbars, bounded by a 1px solid border (`#E2E8F0`).
3. **Table Row States:**
   - *Default:* `#FFFFFF`
   - *Zebra Alternation (Optional):* `#F8FAFC`
   - *Hover:* `#F1F5F9` transition (100ms ease)
   - *Selected:* `#F0FDFA` with a left 3px indicator border in `#0B5F69`
4. **Floating Overlays & Menus (Level 2):** Dropdowns, date-pickers, and flyout filters use `#FFFFFF`, bounded by `#CBD5E1`, with a calibrated structural shadow: `0 4px 12px -2px rgba(15, 23, 42, 0.08), 0 2px 4px -1px rgba(15, 23, 42, 0.04)`.
5. **Modals & Flyouts (Level 3):** Modal windows for official document previews and legal acceptance signatures use a high-order boundary shadow: `0 20px 25px -5px rgba(15, 23, 42, 0.12), 0 8px 10px -6px rgba(15, 23, 42, 0.06)`, framed against a backdrop blur overlay (`rgba(15, 23, 42, 0.4)` with 2px backdrop blur).

## Shapes

The design system maintains a consistent **8px (`0.5rem`) corner radius** across all functional interactive blocks, cards, and input fields. This provides a balance between technical precision and modern interface design.

### Geometry Specifications
- **Cards, Modals & Data Containers:** Standardized at `8px` (`rounded-md` / 0.5rem).
- **Buttons, Form Inputs & Select Triggers:** Standardized at `6px` to `8px` for crisp alignment with tabular row baselines.
- **Status Badges & Pill Tags:** Fully rounded `9999px` (`pill-shaped`) for clear differentiation from squared action buttons and data cells.
- **Nested Inner Elements:** Nested elements (e.g., input addons, segmented control indicators) utilize `4px` (`0.25rem`) to maintain nested geometric consistency.

## Components

### Buttons
- **Primary:** Solid `#0B5F69` background, `#FFFFFF` text, `8px` border radius, standard height of `34px` (desktop compact) or `38px` (default). Hover state: `#073D44`. Active state: scale `0.99`.
- **Secondary / Outline:** `#FFFFFF` background, `#E2E8F0` border, `#073D44` text. Hover state: `#F8FAFC` background with `#CBD5E1` border.
- **Destructive:** Solid `#DC2626` background or outline with `#DC2626` text on `#FEF2F2` background for critical actions (e.g., legal rejection, deletion).

### Status Badges & Chips
- Compact height (`22px`), uppercase `11px` typography (`label-sm`).
- Border radius: `9999px`.
- Composed with an optional `6px` status dot indicator on the leading edge.
- Example: **Süresi Doluyor** (`#D97706` text, `#FFFBEB` background, 1px solid `#FDE68A` border).

### Input Fields & Selects
- Height: `34px` for tight alignment with grid search toolbars.
- Background: `#FFFFFF`. Border: `1px solid #CBD5E1`.
- Focus State: Sharp `0 0 0 1px #0B5F69` border enhancement with subtle teal ring (`0 0 0 3px rgba(11, 95, 105, 0.15)`).
- Placeholder: `#94A3B8`.

### Data Table (Core Component)
- **Header:** Height `36px`, background `#F8FAFC`, border bottom `2px solid #E2E8F0`. Text: `11px` uppercase bold `#64748B`.
- **Cell:** Height `40px` (standard) or `32px` (dense). Font: `13px` / `12px` with `tnum` numbers. Border bottom: `1px solid #F1F5F9`.
- **Row Interactions:** Checkbox multi-select in column 0; sticky action triggers (PDF Download, Detail Flyout) on the far right.

### Checkboxes & Radios
- Size: `16px × 16px`, corner radius `4px` for checkboxes, `50%` for radios.
- Unchecked: `1px solid #CBD5E1` on `#FFFFFF`.
- Checked: `#0B5F69` background with high-contrast `#FFFFFF` check icon.

### Cards & Summary KPI Blocks
- Background `#FFFFFF`, border `1px solid #E2E8F0`, padding `16px`.
- Key metrics (e.g., "Bugün Tebliğ Edilenler", "İtiraz Süresi Dolanlar") feature a heavy `24px` numerical figure, a compact sub-label, and a tinted semantic status badge in the top-right corner.