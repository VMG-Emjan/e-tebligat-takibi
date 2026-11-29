## Brand & Style

The design system establishes a high-performance, precision-engineered SaaS interface dedicated to Turkish Certified Public Accountants (Serbest Muhasebeci Mali Müşavirler - SMMM) and corporate tax compliance teams. The operational stakes are critical: statutory deadlines, tax dispute windows, and legal notifications demand zero cognitive friction and zero ambiguity.

### Design Movement & Core Philosophy
The aesthetic follows **Modern Functional Enterprise Minimalism**. It relies on crisp structural hierarchy, high-density tabular presentation, and subtle low-contrast delineation over decorative embellishment. The UI projects authority, stability, and surgical administrative clarity.

### Emotional Target
- **Absolute Composure & Trust:** Instills immediate confidence that no legal notification (e-Tebligat) or deadline has been missed.
- **Cognitive Clarity Under Load:** Reduces fatigue during long sessions involving hundreds of client company accounts, dense ledger grids, and nested data trees.
- **Administrative Rigor:** Elevates statutory compliance into an organized, trackable, and verifiable workflow.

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