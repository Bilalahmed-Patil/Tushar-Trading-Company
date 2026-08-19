# PRODUCT REQUIREMENTS DOCUMENT (PRD)
## Tushar Trading Company — Landing Page & Product Catalog

| Field | Detail |
|---|---|
| Document version | 1.1 |
| Date | 18 August 2026 |
| Prepared by | Ishrat Patil |
| Status | Ready for development |
| Business | Tushar Trading Company — Multi-brand dealership mega store |
| Location | Kamati Budruk (Kamti), Tal. Mohol, Dist. Solapur, Maharashtra |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Project Goals & Success Metrics](#2-project-goals--success-metrics)
3. [Target Audience](#3-target-audience)
4. [Technical Constraints & Platform](#4-technical-constraints--platform)
5. [Information Architecture](#5-information-architecture)
6. [Feature Specifications](#6-feature-specifications)
   - 6.1 Onboarding Gate (Welcome Modal)
   - 6.2 Header & Navigation
   - 6.3 Hero Section
   - 6.4 Dealership Wall
   - 6.5 Two Doorways (Category Selection)
   - 6.6 Category Landing Pages
   - 6.7 Product Cards & Detail View
   - 6.8 Price-List Capture
   - 6.9 Trust Strip
   - 6.10 Proof Gallery
   - 6.11 Find Us / Location Section
   - 6.12 Sticky WhatsApp CTA
   - 6.13 Footer
7. [Bilingual System (Marathi / English)](#7-bilingual-system)
8. [WhatsApp Integration](#8-whatsapp-integration)
9. [Design System](#9-design-system)
10. [SEO & Structured Data](#10-seo--structured-data)
11. [Performance Budget](#11-performance-budget)
12. [Accessibility Requirements](#12-accessibility-requirements)
13. [Analytics & Tracking](#13-analytics-and-tracking)
14. [Content Exclusions (Hard Rules)](#14-content-exclusions)
15. [Placeholders & Pending Items](#15-placeholders--pending-items)
16. [Future Scope (Phase 2)](#16-future-scope)

---

## 1. EXECUTIVE SUMMARY

Tushar Trading Company is a multi-brand dealership mega store on NH-166 (Solapur–Pandharpur road) selling agricultural and construction materials across 12+ authorized brand dealerships and 1,800+ products. The business serves farmers and builders across 5 talukas in the Solapur district of Maharashtra.

This document defines the requirements for a mobile-first, bilingual (Marathi/English) landing page with an integrated product catalog. The website serves as a **trust-and-capture** tool — it proves the business is real and authorized, showcases the product range with transparent pricing, and converts every visitor into a WhatsApp conversation, phone call, or store visit.

**This is NOT an e-commerce platform.** There is no cart, no checkout, no payment gateway, no online ordering, and no shipping system. Product cards display pricing and specifications for transparency, but every purchase path terminates in a WhatsApp conversation or a physical store visit.

---

## 2. PROJECT GOALS & SUCCESS METRICS

### Primary Goals

1. **Build trust instantly** — prove Tushar Trading is a legitimate, authorized dealer with certificate-backed brand partnerships
2. **Enable product discovery** — let farmers and builders browse the full catalog, see pricing, and understand product specifications without visiting the store
3. **Convert to conversation** — funnel every interested visitor into a WhatsApp chat with pre-filled context (product name, selected variant, price shown)
4. **Capture leads** — collect phone numbers with WhatsApp opt-in consent for the business's price-list distribution list
5. **Drive store visits** — make it effortless to get directions via Google Maps native app

### Success Metrics

| Metric | Target | Measurement |
|---|---|---|
| Page load time (3G, mid-range Android) | < 3 seconds | Lighthouse / WebPageTest |
| WhatsApp CTA click rate | > 15% of visitors | Analytics event tracking |
| Price-list form submissions per month | > 50 leads | Form submission counter |
| Get Directions clicks per month | > 30 | Analytics event tracking |
| Bounce rate | < 50% | Analytics |
| Language toggle usage | Track split | Analytics event tracking |

---

## 3. TARGET AUDIENCE

### Primary: Borewell Farmers (70% of expected traffic)

| Attribute | Detail |
|---|---|
| Language | Marathi-speaking; searches Google in Roman script |
| Location | 60–70 km westward catchment — Mohol, Solapur North/South, Mangalwedha, Sangola, Pandharpur side |
| Crops | Sugarcane, pomegranate, jowar, onion, grapes |
| Age range | 25–65 years |
| Device | Mid-range Android (₹8,000–₹15,000), 4G/rural mobile data |
| Digital literacy | Comfortable with WhatsApp, YouTube, Google Search; less comfortable with complex web interfaces |
| Reading | Stronger in spoken than written Marathi for older users; prefers short lines, icons, and visuals over dense text |
| Shopping behavior | Calls or visits to compare rates; trusts brand names and authorized dealer certificates; word-of-mouth driven |
| Key needs | Drip irrigation, pumps, pipes, sprinklers, filters, fittings, water tanks, sprayers |

### Secondary: Local Builders & Contractors (30% of expected traffic)

| Attribute | Detail |
|---|---|
| Language | Marathi/Hindi bilingual; more comfortable with English technical terms |
| Location | 10–15 km radius around Kamati Budruk |
| Device | Slightly higher-end Android; better connectivity |
| Digital literacy | Moderate; uses apps for material sourcing |
| Shopping behavior | Price-sensitive, bulk buyers; values free delivery and credit terms |
| Key needs | Cement, TMT steel, wire, electricals, plumbing, construction chemicals |

### User Journey Summary

```
User sees link (Google / WhatsApp forward / social media)
    ↓
Opens website → Onboarding modal (phone + language + WhatsApp consent)
    ↓
Lands on homepage → Sees hero, brand wall, trust signals
    ↓
Taps a doorway → Agriculture OR Construction
    ↓
Browses categorized product grid
    ↓
Taps a product → Card opens with image, specs, size/variant selector, live price
    ↓
Taps "WhatsApp वर दर विचारा" → Opens WhatsApp with pre-filled message including product details
    ↓
Conversation with store owner → Sale happens offline
```

---

## 4. TECHNICAL CONSTRAINTS & PLATFORM

### Technology Stack

| Layer | Choice | Rationale |
|---|---|---|
| Markup | Semantic HTML5 | No framework overhead; fastest possible load |
| Styling | Vanilla CSS3 (with CSS custom properties) | No build tools needed; easy to maintain |
| Interaction | Vanilla JavaScript (ES6+) | Language toggle, modal, product card interactions, form handling |
| Hosting | Static hosting (Vercel / Netlify / GitHub Pages) | Free tier sufficient; global CDN; HTTPS included |
| Form backend | Google Sheets API or Formspree | No server to maintain; free tier covers volume |
| Images | WebP with JPEG fallback | Smallest file size with acceptable quality |
| Icons | Inline SVG | No external icon library dependency |

### Performance Constraints

| Constraint | Limit |
|---|---|
| Total page weight (initial load) | < 500 KB |
| Hero image | < 80 KB (compressed WebP) |
| Each product image | < 30 KB (compressed WebP, 400×400) |
| Brand logos | < 5 KB each (optimized SVG or compressed PNG) |
| JavaScript total | < 50 KB (minified) |
| CSS total | < 30 KB (minified) |
| Time to interactive (3G) | < 3 seconds |
| First Contentful Paint | < 1.5 seconds |
| Largest Contentful Paint | < 2.5 seconds |

### Browser Support

| Browser | Minimum Version |
|---|---|
| Chrome for Android | 80+ (covers 95%+ of target audience) |
| Samsung Internet | 14+ |
| UC Browser | Latest |
| Safari (iOS) | 14+ (secondary audience) |
| Desktop Chrome/Firefox/Edge | Latest 2 versions |

### Device Targets

- **Primary:** 5.5"–6.5" Android screen, 720p–1080p resolution
- **Secondary:** 6.5"+ Android, tablets
- **Tertiary:** Desktop (for contractors/office use)

---

## 5. INFORMATION ARCHITECTURE

### Site Map (Single-Page with In-Page Navigation)

```
ONBOARDING MODAL (first visit only)
│
├── HOMEPAGE
│   ├── Header (business name, location, language toggle)
│   ├── Hero (brand film placeholder, promise line, WhatsApp CTA)
│   ├── Dealership Wall (12 brand logos)
│   ├── Two Doorways (Agriculture | Construction)
│   ├── Price-List Capture (lead generation form)
│   ├── Trust Strip ("Why farmers choose us")
│   ├── Proof Gallery (installation photos)
│   ├── Find Us (map, address, hours, delivery info)
│   └── Footer
│
├── AGRICULTURE CATALOG VIEW (in-page expansion or smooth scroll)
│   ├── Category: Water Pumps
│   ├── Category: Pipes (PVC / HDPE / UPVC / CPVC)
│   ├── Category: Micro Irrigation (Drip / Sprinkler / Rain Pipe)
│   ├── Category: Filters & Valves
│   ├── Category: Fittings & Spares
│   ├── Category: Sprayers
│   ├── Category: Water Tanks
│   └── Category: Agriculture Tools & Hardware
│
├── CONSTRUCTION CATALOG VIEW (in-page expansion or smooth scroll)
│   ├── Category: Cement
│   ├── Category: Steel & Wire
│   ├── Category: Electricals
│   ├── Category: Construction Chemicals
│   ├── Category: Plumbing & Sanitary
│   └── Category: Hardware
│
└── PERSISTENT ELEMENTS
    ├── Sticky WhatsApp button (all views)
    ├── Back-to-top button (on scroll)
    └── Language toggle (accessible from all views)
```

---

## 6. FEATURE SPECIFICATIONS

### 6.1 Onboarding Gate (Welcome Modal)

**Purpose:** Capture visitor's phone number, set preferred language, and obtain WhatsApp messaging consent before they enter the site. This serves dual purposes — lead capture and personalization.

**Trigger:** Appears on first visit. On subsequent visits, the stored preference is used (via in-memory session or lightweight cookie).

**Visual Design:**
- Full-screen modal overlay on mobile; centered card on desktop
- Business name prominently displayed at top (text-based logo placeholder)
- Clean, warm background using brand cream (#FBF9F4)
- Minimal fields — fast to complete with one thumb

**Fields:**

| Field | Type | Required | Details |
|---|---|---|---|
| Phone number | Tel input (numeric keypad) | Yes | 10-digit Indian mobile; auto-format with +91 prefix; validate pattern |
| Preferred language | Two large toggle buttons: **मराठी** / **English** | Yes | Marathi pre-selected (default); tapping English switches immediately; visual highlight on selected |
| WhatsApp consent | Checkbox with label | Yes (must be checked) | Label: "मला Tushar Trading कडून WhatsApp वर दर आणि ऑफर मिळवायच्या आहेत / I want to receive rates and offers from Tushar Trading on WhatsApp" |

**Behavior:**
- Phone number field opens numeric keypad on mobile (`inputmode="tel"`)
- Real-time validation: show green checkmark when 10 digits entered
- Language toggle immediately changes the modal text to the selected language (preview of the bilingual experience)
- Submit button: **"पुढे चला →" / "Continue →"** — large, full-width, high-contrast (amber #C0761A on dark green #1B4332)
- On submit: store phone + language preference + consent timestamp
- Data is sent to the backend (Google Sheets or equivalent) for the lead list
- If user dismisses (X button or tap outside): show the site in Marathi (default) without capturing data; do NOT block access — the onboarding is encouraged but not mandatory
- Skip option: small text link below submit — "नंतर करा / Skip for now" — accessible but not prominent

**Validation Rules:**
- Phone: exactly 10 digits, starts with 6/7/8/9
- Consent: must be checked to submit (but skip remains available)
- If validation fails: inline error message below the field in red, in the selected language

**Data Captured:**

```json
{
  "phone": "9876543210",
  "language": "mr",
  "whatsapp_consent": true,
  "consent_timestamp": "2026-08-18T10:30:00+05:30",
  "source": "website_onboarding"
}
```

---

### 6.2 Header & Navigation

**Layout (mobile-first):**

```
┌─────────────────────────────────────────────┐
│  [Logo - language-aware]        [MR | EN]   │
│  कामती बुद्रुक, मोहोळ                       │
└─────────────────────────────────────────────┘
```

**Specifications:**

- **Logo (bilingual switching):** The business has two branded logo versions — an English version ("TUSHAR TRADING COMPANY" with gear-leaf icon) and a Marathi version ("तुषार ट्रेडिंग कंपनी" with gear-leaf icon). The logo MUST switch dynamically based on the active language:
  - When `data-lang="mr"`: display the Marathi logo
  - When `data-lang="en"`: display the English logo
  - Implementation: two `<img>` tags with `.mr` and `.en` classes, controlled by the same CSS toggle system used for all bilingual content
  - Logo images: optimized PNG or SVG, max 40 KB each. Both versions include the gear-leaf brand mark (half gear + two leaves + water drop — representing agriculture, construction, and irrigation)
  - Alt text: "तुषार ट्रेडिंग कंपनी लोगो" (MR) / "Tushar Trading Company Logo" (EN)
  - Logo height: 48px on mobile, 56px on desktop. Maintain aspect ratio.
  - The logo acts as a home/scroll-to-top button when tapped

- **Location line:** Single line beneath the logo — "कामती बुद्रुक, ता. मोहोळ, जि. सोलापूर" / "Kamati Budruk, Tal. Mohol, Dist. Solapur"
- **Language toggle:** Compact pill-style toggle in the top-right corner. Active language highlighted with amber (#C0761A) background. Switches ALL page content instantly — including the logo — with no page reload. Tap target minimum 44×44px.
- **Background:** Deep green (#1B4332) with cream (#FBF9F4) text
- **Sticky behavior:** Header becomes a compact sticky bar on scroll (reduced height, logo scaled to 32px + language toggle only)
- **No hamburger menu:** This is a single-page site; all navigation is inline scrolling. No nav links needed.

**Logo Assets Required:**

| Asset | File | Dimensions | Max Size |
|---|---|---|---|
| English logo (full) | `logo-en.png` or `logo-en.svg` | Height 56px, auto width | 40 KB |
| Marathi logo (full) | `logo-mr.png` or `logo-mr.svg` | Height 56px, auto width | 40 KB |
| Icon-only (favicon/compact) | `logo-icon.png` | 32×32px | 5 KB |
| OG image logo | `logo-og.png` | 1200×630px (centered on brand surface) | 80 KB |

---

### 6.3 Hero Section

**Purpose:** Immediately communicate what Tushar Trading is and drive the first WhatsApp conversation.

**Layout:**

```
┌─────────────────────────────────────────────┐
│                                             │
│   [Brand Film / Hero Image Placeholder]     │
│                                             │
│   शेतीसाठी आणि बांधकामासाठी —              │
│   सर्व एकाच ठिकाणी.                         │
│                                             │
│   सोलापूर–पंढरपूर रोडवरील एकच काउंटर —     │
│   अस्सल ब्रँड, आजच स्टॉकमध्ये.              │
│                                             │
│   ┌─────────────────────────────────────┐   │
│   │  WhatsApp वर दर विचारा  📱         │   │
│   └─────────────────────────────────────┘   │
│                                             │
│   दुकानाचा पत्ता पहा →                      │
│                                             │
└─────────────────────────────────────────────┘
```

**Specifications:**
- **Brand film area:** Full-width container with 16:9 aspect ratio. Initially shows a high-quality placeholder image of the store exterior or product range. When the brand film is delivered, this becomes an auto-playing muted video with a play/pause toggle. Video must be lazy-loaded and compressed (< 2 MB for 30-second clip).
- **Headline:** The main promise in large display type (28px mobile, 48px desktop). Deep green text on cream background, or cream text on a dark overlay if placed over the image/video.
- **Sub-headline:** Supporting detail in regular weight, slightly smaller (16px mobile, 20px desktop).
- **Primary CTA:** Full-width button on mobile. Amber (#C0761A) background, white text, rounded corners (8px radius). Text: "WhatsApp वर दर विचारा 📱" / "Ask a rate on WhatsApp 📱". Opens wa.me link with pre-filled greeting.
- **Secondary CTA:** Text link with arrow. Opens Google Maps in native app (geo: intent link on Android, maps: on iOS).
- **Animation:** Subtle fade-in on load (respecting prefers-reduced-motion). No parallax or scroll-jacking — these break on low-end devices.

---

### 6.4 Dealership Wall

**Purpose:** Display all 12 authorized brand logos as the primary trust signal.

**Layout:**

```
┌─────────────────────────────────────────────┐
│                                             │
│   आमच्याकडे मिळणारे अधिकृत ब्रँड            │
│   Our authorised brands                     │
│                                             │
│   १२+ ब्रँडचे अधिकृत डीलर — सीलबंद,       │
│   अस्सल माल, वॉरंटीसह                       │
│                                             │
│   ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐         │
│   │ KSB │ │ KBR │ │Swstk│ │Finlx│         │
│   └─────┘ └─────┘ └─────┘ └─────┘         │
│   ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐         │
│   │ RDK │ │SupJt│ │Ultra│ │Vicat│         │
│   └─────┘ └─────┘ └─────┘ └─────┘         │
│   ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐         │
│   │Polad│ │TATAs│ │TATAw│ │Lisha│         │
│   └─────┘ └─────┘ └─────┘ └─────┘         │
│                                             │
│   "अधिकृत डीलर" badge on each              │
│                                             │
└─────────────────────────────────────────────┘
```

**Specifications:**
- **Grid:** 4 columns on mobile (3 columns if logos are detailed), 6 columns on desktop
- **Logo cards:** Each logo sits in a white card with subtle border (1px #E0E0E0), 8px border-radius, 16px padding. Aspect ratio 1:1 or 3:2 depending on logo shape.
- **"अधिकृत डीलर" / "Authorised Dealer" badge:** Small green badge below each logo. Uses a subtle certificate/shield icon.
- **Grouping:** Logos are visually grouped under two labels — "शेती / Agriculture" (KSB, KBR, Swastik, Finolex Plasson, RDK Plast, Superjet) and "बांधकाम / Construction" (Ultratech, Vicat, Polad Steel, TATA Shakti, TATA Wireon, Lisha)
- **Interaction:** Tapping a brand logo scrolls to products from that brand in the catalog (if catalog view is open)
- **Image format:** Optimized SVG or compressed PNG, < 5 KB each. Alt text includes brand name and "authorised dealer" for SEO.

**Brand List (exactly these 12 — no additions or substitutions without client confirmation):**

| Category | Brands |
|---|---|
| Agriculture | KSB, KBR Pumps, Swastik Pipes, Finolex Plasson, RDK Plast, Superjet (Amit Sales) |
| Construction | Ultratech, Vicat, Polad Steel, TATA Shakti, TATA Wireon, Lisha |

---

### 6.5 Two Doorways (Category Selection)

**Purpose:** The primary navigation fork. User chooses between Agriculture and Construction to enter the relevant product catalog.

**Layout:**

```
┌─────────────────────────────────────────────┐
│                                             │
│  ┌───────────────────┐ ┌─────────────────┐  │
│  │                   │ │                 │  │
│  │   🌾              │ │   🏗️            │  │
│  │                   │ │                 │  │
│  │   शेतीसाठी        │ │  बांधकामासाठी    │  │
│  │   Agriculture     │ │  Construction   │  │
│  │                   │ │                 │  │
│  │   पंप · पाईप ·    │ │  सिमेंट · स्टील  │  │
│  │   ठिबक · तुषार    │ │  · इलेक्ट्रिकल  │  │
│  │                   │ │                 │  │
│  │   ─────────────   │ │  ─────────────  │  │
│  │   पहा →           │ │  पहा →          │  │
│  │                   │ │                 │  │
│  └───────────────────┘ └─────────────────┘  │
│                                             │
│  🚚 बांधकाम: 10 किमी परिसरात मोफत डिलिव्हरी │
│                                             │
└─────────────────────────────────────────────┘
```

**Specifications:**
- **Layout:** Two equal cards side by side on mobile (each taking ~48% width with gap). Full interaction area — the entire card is tappable, not just the text.
- **Card design:** Tall cards (aspect ratio ~3:4 on mobile). Background image or illustration representing the category (placeholder: solid color gradient or textured background). Deep green (#1B4332) card for Agriculture, slightly lighter shade for Construction.
- **Icon:** A large, simple category icon (agricultural tool for farming, building for construction) — inline SVG, not emoji.
- **Category name:** Bold, large text (22px mobile). Both Marathi and English names displayed.
- **Product preview line:** A single line listing key product types in that category. Helps the user confirm they're tapping the right card.
- **CTA:** "पहा → / Browse →" text link at the bottom of each card.
- **Delivery badge:** Below the Construction card — "🚚 10 किमी परिसरात मोफत डिलिव्हरी / Free delivery within 10 km" — highlighted with amber background strip.

**Behavior on tap:**
- Smooth scroll to the relevant category catalog section (see 6.6)
- The doorway cards remain accessible via a back/up button within the catalog
- URL hash updates (#agriculture or #construction) for shareability

---

### 6.6 Category Landing Pages (Catalog Views)

**Purpose:** After tapping a doorway, the user sees a clean, categorized grid of product sub-categories within Agriculture or Construction.

**Agriculture Categories:**

| Category | Sub-items | Icon suggestion |
|---|---|---|
| Water Pumps | Agricultural pumps, domestic pumps, submersible pumps, tillu pumps (KSB, KBR) | Pump icon |
| Pipes | PVC, HDPE, UPVC, CPVC pipes (Swastik, Finolex) | Pipe cross-section icon |
| Micro Irrigation | Drip laterals, emitters, sprinklers, rain pipe (Finolex Plasson, RDK Plast) | Water drop icon |
| Filters & Valves | Sand filters, screen filters, disc filters, venturi, foot valves | Filter icon |
| Fittings & Spares | Grommets, take-offs, joiners, end caps | Wrench icon |
| Sprayers | Manual sprayers (Superjet / Amit Sales) | Sprayer icon |
| Water Tanks | Various capacities | Tank icon |
| Agriculture Tools & Hardware | Miscellaneous farm tools | Tool icon |

**Construction Categories:**

| Category | Sub-items | Icon suggestion |
|---|---|---|
| Cement | Ultratech, Vicat — various grades | Cement bag icon |
| Steel & Wire | TMT bars, binding wire (Polad, TATA Shakti, TATA Wireon) | Steel bar icon |
| Electricals | Switches, starters, pump cable (Lisha) | Plug/switch icon |
| Construction Chemicals | Waterproofing, admixtures | Chemical bottle icon |
| Plumbing & Sanitary | Fittings, fixtures | Tap icon |
| Hardware | General construction hardware | Hammer icon |

**Layout:**

```
┌─────────────────────────────────────────────┐
│  ← मागे   शेतीसाठी उत्पादने                  │
│            Agricultural Products            │
├─────────────────────────────────────────────┤
│                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │  💧       │  │  🔧       │  │  💧       │  │
│  │ पंप       │  │ पाईप      │  │ ठिबक      │  │
│  │ Pumps    │  │ Pipes    │  │ Drip     │  │
│  │ 45+ items│  │ 120+     │  │ 80+      │  │
│  └──────────┘  └──────────┘  └──────────┘  │
│                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │  🔩       │  │  ⚙️       │  │  🧴       │  │
│  │ फिल्टर    │  │ फिटिंग्ज  │  │ फवारणी   │  │
│  │ Filters  │  │ Fittings │  │ Sprayers │  │
│  │ 30+      │  │ 200+     │  │ 15+      │  │
│  └──────────┘  └──────────┘  └──────────┘  │
│                                             │
└─────────────────────────────────────────────┘
```

**Specifications:**
- **Grid:** 3 columns on mobile (compact cards), 4 on tablet, 6 on desktop
- **Category cards:** Square-ish aspect ratio. White background, subtle shadow, 8px border-radius. Each card has: icon (40px SVG), Marathi category name (bold, 16px), English name (regular, 14px, muted color), approximate item count.
- **Back button:** "← मागे / ← Back" in the top-left to return to homepage. Also scrolls back to doorways.
- **Section header:** Category name in both languages, with a subtle green underline accent.
- **Tap behavior:** Tapping a category card expands inline (accordion-style) or scrolls to a product grid below showing individual products in that category.
- **Search bar:** A simple search/filter input at the top of the catalog — searches product names in both Marathi and English. Placeholder text: "उत्पादन शोधा... / Search products..." — filters the grid in real-time as the user types.

---

### 6.7 Product Cards & Detail View

**Purpose:** Display individual products with images, specifications, size/variant selection, and dynamic pricing. This is the core browse-and-inquire experience.

**CRITICAL DESIGN NOTE:** These cards display pricing for transparency and comparison. They do NOT enable purchase. Every card's primary action is "Ask rate on WhatsApp" — which opens a WhatsApp conversation with the product details pre-filled. The word "buy", "order", "add to cart", or "checkout" must NEVER appear anywhere.

#### 6.7.1 Product Card (Grid View)

```
┌─────────────────────┐
│  ┌─────────────────┐ │
│  │                 │ │
│  │   [Product      │ │
│  │    Image]       │ │
│  │                 │ │
│  └─────────────────┘ │
│                      │
│  Finolex Plasson     │
│  ठिबक लॅटरल 16mm     │
│  Drip Lateral 16mm   │
│                      │
│  ₹ 3.50 / मीटर       │
│                      │
│  ★★★★☆ (Authorised)  │
│                      │
│  [WhatsApp वर विचारा] │
└─────────────────────┘
```

**Card Specifications:**
- **Image area:** Top 60% of the card. Product photo on white background. WebP format, 400×400px, < 30 KB. Lazy-loaded. Placeholder: colored background with product category icon until image loads.
- **Brand name:** Small text above product name, in muted color. Links to the brand logo in the dealership wall.
- **Product name:** Bold, 16px. Marathi name primary, English below in 14px regular weight.
- **Price:** Prominent display in amber (#C0761A), bold. Format: "₹ [price] / [unit]" where unit is per piece, per meter, per bag, per kg, etc. as appropriate.
- **Trust badge:** Instead of star ratings (which imply reviews we don't have), show an "अधिकृत / Authorised" badge with a small shield icon in green.
- **CTA button:** Full card width. Amber (#C0761A) background. Text: "WhatsApp वर विचारा" / "Ask on WhatsApp"
- **Grid layout:** 2 columns on mobile (with 12px gap), 3 on tablet, 4 on desktop

#### 6.7.2 Product Detail Card (Expanded View / Modal)

When a user taps a product card, a detail modal/overlay opens with full specifications and variant selection.

```
┌─────────────────────────────────────────────┐
│  ✕                                          │
│                                             │
│  ┌─────────────────────────────────────────┐ │
│  │                                         │ │
│  │         [Product Image - Large]         │ │
│  │                                         │ │
│  │    ○  ○  ●  ○   (image dots if multi)   │ │
│  └─────────────────────────────────────────┘ │
│                                             │
│  Finolex Plasson                            │
│  ठिबक लॅटरल / Drip Lateral                  │
│  ──────────────────────────────             │
│                                             │
│  अधिकृत डीलर ✓  │  स्टॉकमध्ये ✓              │
│                                             │
│  ── आकार निवडा / Select Size ──             │
│                                             │
│  ┌──────┐  ┌──────┐  ┌──────┐              │
│  │ 12mm │  │ 16mm │  │ 20mm │              │
│  │      │  │ ████ │  │      │              │
│  └──────┘  └──────┘  └──────┘              │
│                                             │
│  ── लांबी निवडा / Select Length ──           │
│                                             │
│  ┌────────┐  ┌────────┐  ┌────────┐        │
│  │ 100 m  │  │ 200 m  │  │ 500 m  │        │
│  └────────┘  └────────┘  └────────┘        │
│                                             │
│  ──────────────────────────────             │
│                                             │
│           ₹ 3.50 / मीटर                     │
│           एकूण: ₹ 700.00                    │
│           (200 m × ₹3.50)                   │
│                                             │
│  ┌─────────────────────────────────────────┐ │
│  │    WhatsApp वर दर विचारा  📱            │ │
│  └─────────────────────────────────────────┘ │
│                                             │
│  ┌─────────────────────────────────────────┐ │
│  │    📞 फोन करा / Call us                  │ │
│  └─────────────────────────────────────────┘ │
│                                             │
│  ℹ️ दर अंदाजे आहेत. अंतिम दर दुकानात        │
│     उपलब्ध. / Prices are indicative.       │
│     Final rates available at store.         │
│                                             │
└─────────────────────────────────────────────┘
```

**Detail Card Specifications:**

**Image Gallery (reference: Shah Agro Agency product pages):**
- Primary large image with swipeable carousel for multiple product photos
- Thumbnail strip below the main image (horizontal scroll, 4 visible at a time)
- Large image: full modal width, 1:1 aspect ratio on white background
- Tap on thumbnail → swap main image (instant, no loading delay)
- If only one image exists, hide thumbnails — no fake placeholder images

**Product Info Panel:**
- **Brand name** with brand logo (small, top of info area) — e.g., "KSB" with mini KSB logo
- **Product name** in Marathi (bold, 20px) and English (regular, 16px)
- **SKU / Model number** (small, muted text — useful for WhatsApp conversations when referencing exact items)
- **Two inline badges:** "अधिकृत डीलर ✓ / Authorised ✓" and "स्टॉकमध्ये ✓ / In stock ✓" — green badges. If out of stock: red "स्टॉक नाही / Out of stock" badge with the WhatsApp CTA text changing to "उपलब्धता विचारा / Ask availability"

**Key Specifications Strip (inspired by Shah Agro's spec layout):**
A compact key-value grid showing product-specific specs. Fields vary by product type:

| Product Type | Spec Fields Shown |
|---|---|
| Pipes | Material, Inner Diameter, Length, Weight, ISI marking |
| Pumps | HP, Phase (single/three), Head (m), Discharge (LPM), Inlet/Outlet size |
| Drip laterals | Diameter, Wall thickness, Dripper spacing, Flow rate, Roll length |
| Cement | Grade (OPC 43/53/PPC), Bag weight, Brand |
| Steel (TMT) | Grade (Fe 500/550), Diameter, Length, Bundle weight |
| Fittings | Material (PP/PVC/brass), Size, Pack quantity |
| Filters | Type (sand/screen/disc), Inlet/outlet size, Mesh size, Flow rate |
| Sprayers | Tank capacity, Pump type (manual/battery), Spray range |

Display format: 2-column grid of icon + label + value, compact spacing.

**Variant Selectors:**

The variant selectors adapt to the product type. Not all products have all variants. The system supports these variant types:

| Variant Type | Applicable Products | Examples |
|---|---|---|
| Size / Diameter | Pipes, drip laterals, fittings | 12mm, 16mm, 20mm, 25mm, 32mm, 40mm, 50mm, 63mm, 75mm, 90mm, 110mm |
| Length | Pipes, drip laterals, wires | 30m, 50m, 100m, 200m, 500m, 1000m |
| Weight | Cement, steel | 25 kg, 50 kg bags; per kg for steel |
| Capacity / HP | Pumps, motors | 0.5 HP, 1 HP, 1.5 HP, 2 HP, 3 HP, 5 HP, 7.5 HP, 10 HP |
| Volume | Tanks, chemicals | 200L, 500L, 1000L, 2000L, 5000L |
| Grade | Cement, steel | OPC 43, OPC 53, PPC, Fe 500, Fe 550 |
| Type | Filters, valves | Sand filter, screen filter, disc filter |

**Selector UI:**
- Each variant type appears as a labeled row with horizontally scrollable pill buttons
- Selected variant has amber (#C0761A) border and fill
- Unselected variants have light border on white
- Tap target: minimum 44×44px per pill
- Only show variant types relevant to the specific product

**Dynamic Pricing:**
- Price updates instantly when variant selection changes
- Shows: unit price (₹ X / unit), total calculation if quantity-based (₹ X × quantity = ₹ total)
- Price display is prominent — amber color (#C0761A), 24px bold
- Disclaimer line always visible: "दर अंदाजे आहेत. अंतिम दर दुकानात उपलब्ध. / Prices are indicative. Final rates available at store."

**CTAs (bottom of card):**
1. **Primary:** "WhatsApp वर दर विचारा 📱 / Ask rate on WhatsApp 📱" — amber button, full width
2. **Secondary:** "📞 फोन करा / Call us" — outlined button, full width

**WhatsApp Pre-filled Message (on primary CTA tap):**

```
Marathi:
नमस्कार, मला या उत्पादनाबद्दल माहिती हवी आहे:

उत्पादन: ठिबक लॅटरल (Drip Lateral)
ब्रँड: Finolex Plasson
आकार: 16mm
लांबी: 200 m
दाखवलेला दर: ₹3.50/m (एकूण ₹700)

कृपया अंतिम दर कळवा.

English:
Hello, I need information about:

Product: Drip Lateral
Brand: Finolex Plasson
Size: 16mm
Length: 200 m
Shown rate: ₹3.50/m (Total ₹700)

Please confirm the final rate.
```

**Related Products Section (reference: Shah Agro's "More Like" section):**
- Below the CTAs, show a horizontal scrollable strip of 4–8 related products
- Heading: "संबंधित उत्पादने / Related Products"
- Related products are determined by: same sub-category, same brand, or complementary items (e.g., a pipe product shows fittings; a pump shows cables and panels)
- Each related product shows: thumbnail, name, price, and a tap target that opens its own detail card
- This keeps the user browsing within the catalog without going back to the grid

**Product Description Section:**
- Below related products (scrollable area)
- **Short description** (2–3 lines): What the product is and what it's used for, in plain Marathi/English — written for a farmer, not a search engine
- **Features list** (4–6 bullet points): Key selling points. Example for drip pipe:
  - UV stabilized — टिकाऊ, उन्हात खराब होत नाही / Durable, UV resistant
  - Leak-proof connections — गळती नाही / No leakage
  - Flexible — वळवायला सोपे / Easy to bend and install
  - Compatible with standard fittings — सर्व स्टँडर्ड फिटिंग्जसोबत चालते
- **Application note** (1 line): Which crops or use cases suit this product. Example: "ऊस, डाळिंब, द्राक्ष — सर्व पिकांसाठी योग्य / Suitable for sugarcane, pomegranate, grapes — all crops"

**Close behavior:**
- X button in top-right corner (44×44px tap target)
- Tap outside the modal to close
- Swipe down to close (mobile)
- Pressing back (Android hardware/gesture back) closes the modal, does NOT navigate away from the page

---

### 6.8 Price-List Capture

**Purpose:** Lead generation — collect name and phone number in exchange for a daily/weekly price list delivered via WhatsApp.

**Layout:**

```
┌─────────────────────────────────────────────┐
│                                             │
│   📋 आजची दरसूची मिळवा                       │
│      Get today's price list                 │
│                                             │
│   नाव आणि मोबाईल नंबर द्या, दरसूची          │
│   WhatsApp वर मिळवा.                        │
│                                             │
│   ┌─────────────────────────────────────┐   │
│   │  तुमचे नाव / Your name             │   │
│   └─────────────────────────────────────┘   │
│   ┌─────────────────────────────────────┐   │
│   │  मोबाईल नंबर / Mobile number       │   │
│   └─────────────────────────────────────┘   │
│                                             │
│   ☐ क्रमांक दिल्याने Tushar Trading कडून    │
│     WhatsApp संदेश येण्यास संमती मिळते.      │
│                                             │
│   ┌─────────────────────────────────────┐   │
│   │     दरसूची मिळवा / Get price list   │   │
│   └─────────────────────────────────────┘   │
│                                             │
└─────────────────────────────────────────────┘
```

**Specifications:**
- **Background:** Subtle green tint (#1B4332 at 5% opacity) to differentiate from surrounding sections
- **Form fields:** Two inputs — name (text) and mobile number (tel). Large inputs (48px height), generous padding, 16px font size (prevents iOS zoom-on-focus)
- **Consent checkbox:** Required. Full bilingual text. Checkbox minimum 24×24px.
- **Submit button:** Full-width, amber background. Text: "दरसूची मिळवा / Get price list"
- **On submit:** Data sent to backend; opens WhatsApp with pre-filled message "नमस्कार [Name], मला दरसूची हवी आहे" so the owner can respond with the PDF
- **Success state:** Replace form with "✓ दरसूची WhatsApp वर पाठवली जाईल / Price list will be sent on WhatsApp" confirmation message
- **If user already submitted via onboarding:** Pre-fill the phone number from the onboarding data; only ask for name

---

### 6.9 Trust Strip — "Why Farmers Choose Us"

**Purpose:** Five concise trust differentiators that address the farmer's real concerns.

**Layout:** Horizontal scrollable strip on mobile; 5-column grid on desktop.

**Trust Points (exactly these 5):**

| # | Marathi | English | Icon |
|---|---|---|---|
| 1 | अधिकृत डीलर | Authorised dealer | Certificate/shield |
| 2 | अस्सल, सीलबंद माल | Genuine sealed stock | Sealed box |
| 3 | आजच स्टॉकमध्ये | In stock today | Warehouse/shelf |
| 4 | पंप दुरुस्ती आमच्याकडेच | We service what we sell | Wrench/repair |
| 5 | मराठीत सल्ला | Advice in Marathi | Speech bubble |

**Specifications:**
- Each trust point: icon (48px SVG), headline (bold, 16px), one-line supporting text (14px, muted)
- Supporting text examples:
  - 1: "12+ ब्रँडचे सर्टिफिकेट / Certificates for 12+ brands"
  - 2: "ISI मार्क पाईप, ब्रँड कार्टन, वॉरंटी / ISI-marked pipes, brand cartons, warranty"
  - 3: "1,800+ उत्पादने — तुम्हाला हवे ते आज मिळेल / 1,800+ products on our shelf today"
  - 4: "KSB आणि Synchron पंपांची दुरुस्ती / In-house KSB & Synchron pump service"
  - 5: "पंप निवड, ठिबक लेआउट, फिल्टर सल्ला / Pump selection, drip layout, filter guidance"
- Mobile: horizontally scrollable with snap-to-card behavior. Partial next card visible (peek) to indicate scrollability.
- Cards have cream background with subtle left border in green.

---

### 6.10 Proof Gallery

**Purpose:** Show real installations, deliveries, and the physical store to build trust.

**Specifications:**
- **Heading:** "आमची कामं / Our work"
- **Sub:** "मोहोळ, मंगळवेढा, सांगोला आणि सोलापूर तालुक्यांमधील इंस्टॉलेशन / Installations across Mohol, Mangalwedha, Sangola and Solapur talukas"
- **Layout:** Masonry-style grid on desktop; vertically stacked full-width cards on mobile
- **Each card:** Photo + one-line caption (location, type of work). Example: "ठिबक सिंचन इंस्टॉलेशन — मोहोळ / Drip irrigation installation — Mohol"
- **Placeholder state:** Until shoot day, show 4–6 placeholder cards with the text "फोटो लवकरच / Photos coming soon" and category icons
- **Image requirements:** All photos must be WebP, < 50 KB each, lazy-loaded. Every person shown requires documented signed consent (per client instruction).
- **No fake content:** Do NOT use stock photos. Placeholder cards are acceptable; fake testimonials or borrowed installation photos are not.

---

### 6.11 Find Us / Location Section

**Purpose:** Make it effortless to visit the store, call, or message.

**Layout:**

```
┌─────────────────────────────────────────────┐
│                                             │
│   📍 आम्हाला भेटा / Find us                 │
│                                             │
│   कामती बुद्रुक, ता. मोहोळ, जि. सोलापूर     │
│   महाराष्ट्र — सोलापूर–पंढरपूर रोड (NH-166)  │
│                                             │
│   ⏰ सकाळी ९:०० – संध्या. ७:०० (PENDING)     │
│                                             │
│   🚛 शेती: ~70 किमी पर्यंत (पेड डिलिव्हरी)   │
│   🚚 बांधकाम: 10 किमी मोफत डिलिव्हरी        │
│                                             │
│   ┌─────────────────────────────────────┐   │
│   │      📍 Google Maps दिशा पहा         │   │
│   └─────────────────────────────────────┘   │
│   ┌─────────────────────────────────────┐   │
│   │      📞 फोन करा / Call us            │   │
│   └─────────────────────────────────────┘   │
│   ┌─────────────────────────────────────┐   │
│   │      💬 WhatsApp करा                 │   │
│   └─────────────────────────────────────┘   │
│                                             │
│   🛣️ सोलापूर शहरापासून ~25 किमी पश्चिम     │
│      मोहोळ पासून ~19 किमी                    │
│      कुरूळ पासून ~7 किमी                     │
│                                             │
└─────────────────────────────────────────────┘
```

**Specifications:**
- **No embedded Google Map iframe.** Maps iframes are heavy (200+ KB) and slow on rural data. Instead, use a static map image (< 40 KB) that links to Google Maps, or simply the three CTA buttons.
- **Get Directions button:** Opens Google Maps with the store's coordinates using an intent URL. On Android, this opens the Maps app directly. Format: `https://www.google.com/maps/dir/?api=1&destination=[lat],[lng]`
- **Distance landmarks:** Show distances from known reference points (Solapur city, Mohol town, Kurul) — this is how rural users navigate. They know their distance to Mohol, not their GPS coordinates.
- **Delivery info:** Two lines — Agriculture (paid delivery up to ~70 km), Construction (free within 10 km). Clear visual distinction between the two.
- **Store hours:** PENDING client confirmation. Show placeholder with "PENDING" note for development, to be updated before launch.
- **Call button:** `tel:` link. Opens phone dialer. Number PENDING.
- **WhatsApp button:** wa.me link with pre-filled message "नमस्कार, मला तुमच्या दुकानाबद्दल माहिती हवी आहे / Hello, I'd like to know about your store"

---

### 6.12 Sticky WhatsApp CTA

**Purpose:** Persistent, always-accessible WhatsApp button visible on every screen.

**Specifications:**
- **Position:** Fixed bottom-right corner, 16px from edge
- **Size:** 56px circular button (matching Material Design FAB size)
- **Color:** WhatsApp green (#25D366) with white WhatsApp icon
- **Shadow:** Subtle drop shadow for elevation
- **Behavior:** Always visible except when a product detail modal is open (the modal has its own WhatsApp CTA)
- **Tap:** Opens wa.me link with generic greeting
- **Label:** On first appearance, show a tooltip/chip "WhatsApp करा →" / "WhatsApp us →" that auto-dismisses after 3 seconds
- **Animation:** Gentle pulse animation on first load (2 pulses, then stops). Respects prefers-reduced-motion.

---

### 6.13 Footer

**Specifications:**
- **Background:** Deep green (#1B4332)
- **Content:** Business name, full address, email (tushartradingco10@gmail.com), phone (PENDING), social links (PENDING)
- **Legal line:** "© 2025–2026 Tushar Trading Company. All brand names and logos are property of their respective owners."
- **Disclaimer:** "सर्व दर अंदाजे आहेत आणि बदलू शकतात. अंतिम दरासाठी दुकानाशी संपर्क साधा. / All prices are indicative and subject to change. Contact the store for final rates."
- **No links to external pages** (no About, no Privacy Policy page — unless legally required by hosting platform)

---

## 7. BILINGUAL SYSTEM (MARATHI / ENGLISH)

### Implementation Approach

**Method:** Client-side language toggle using JavaScript. All text content exists in both languages within the HTML, controlled by a `data-lang` attribute on the `<html>` element.

**Architecture:**

```html
<html data-lang="mr">
  ...
  <h2>
    <span class="mr">आमच्याकडे मिळणारे अधिकृत ब्रँड</span>
    <span class="en">Our authorised brands</span>
  </h2>
  ...
</html>
```

```css
[data-lang="mr"] .en { display: none; }
[data-lang="en"] .mr { display: none; }
```

**Rules:**
1. **Marathi is the default language.** The page loads in Marathi. The `<html>` element starts with `data-lang="mr"`.
2. **Toggle is instant.** No page reload, no network request. Pure CSS display switching.
3. **Language preference persists** via localStorage (or session cookie). On return visits, the page loads in the user's last-selected language.
4. **Every user-facing text has both versions.** No section is English-only or Marathi-only.
5. **The brand logo switches with the language.** The Marathi logo (Devanagari text + gear-leaf icon) displays when `data-lang="mr"`, the English logo (Roman text + gear-leaf icon) displays when `data-lang="en"`. Same CSS mechanism as all other bilingual content — two `<img>` tags with `.mr`/`.en` classes. The gear-leaf icon is identical in both; only the text changes.
6. **Technical nouns stay in their common form.** Terms like "Drip Set", "Foot Valve", "HP", "CPVC", "PVC" remain in English even in Marathi mode, because that's how farmers use them. Don't force-translate technical terms that would become unrecognizable.
7. **Numbers use standard Arabic numerals** (1, 2, 3) in both languages, not Devanagari numerals — matching how prices and phone numbers appear in the real world.
8. **HTML lang attribute updates** when toggling — `<html lang="mr">` or `<html lang="en">` — for screen readers and search engines.
9. **Meta tags:** Include both languages in meta description. Title tag in English for Google discoverability.

### Font Requirements for Marathi

- **Devanagari display font:** Noto Sans Devanagari (Google Fonts) — excellent readability, multiple weights, free. Load only weights 400 and 700.
- **Latin display font:** To complement Noto Sans Devanagari, use Noto Sans or a paired serif like Source Serif 4 for English headlines.
- **Font loading strategy:** Use `font-display: swap` to prevent invisible text on slow connections. Preload the Devanagari font file since it's needed on first paint.
- **Subset:** Load only the Devanagari Unicode range needed for Marathi (U+0900–U+097F, U+200C–U+200D) to minimize file size.

---

## 8. WHATSAPP INTEGRATION

### Deep Link Structure

All WhatsApp CTAs use the `https://wa.me/91XXXXXXXXXX` format (number PENDING). Each CTA includes a unique pre-filled message with UTM-style source parameters for attribution.

### CTA → Message Mapping

| CTA Location | Pre-filled Message (MR) | Source Tag |
|---|---|---|
| Hero | नमस्कार, दर हवा आहे — | ?source=hero |
| Product card | नमस्कार, मला [Product] बद्दल माहिती हवी — [Brand], [Size], [Price shown] | ?source=product&id=[SKU] |
| Price-list form | नमस्कार, मी [Name], मला दरसूची हवी आहे | ?source=pricelist |
| Construction doorway | नमस्कार, मला बांधकाम साहित्याबद्दल विचारायचे आहे | ?source=construction |
| Find Us | नमस्कार, मला तुमच्या दुकानाबद्दल माहिती हवी | ?source=findus |
| Sticky button | नमस्कार — | ?source=sticky |

### Attribution Tracking

The `text` parameter in the wa.me URL encodes the source section. This lets the business owner see which part of the website generated each inquiry — no analytics backend needed, just reading the first message.

### Price-List Form → WhatsApp Flow

1. User fills name + phone + consent checkbox
2. On submit: data saved to Google Sheet
3. Immediately after: redirect to wa.me link with message "नमस्कार, मी [Name], मला आजची दरसूची हवी आहे / Hello, I'm [Name], I'd like today's price list"
4. Store owner responds with the PDF price list via WhatsApp

---

## 9. DESIGN SYSTEM

### Color Palette

| Token | Hex | Usage |
|---|---|---|
| `--color-primary` | `#1B4332` | Header, footer, backgrounds, trust badges |
| `--color-primary-light` | `#2D6A4F` | Hover states, secondary backgrounds |
| `--color-accent` | `#C0761A` | CTAs, prices, selected states, highlights |
| `--color-accent-hover` | `#A86515` | Button hover/active states |
| `--color-surface` | `#FBF9F4` | Page background, card backgrounds |
| `--color-surface-alt` | `#F0EDE5` | Alternate section backgrounds |
| `--color-ink` | `#16281E` | Body text |
| `--color-ink-muted` | `#4A635A` | Secondary text, captions |
| `--color-success` | `#2D6A4F` | In-stock badges, checkmarks |
| `--color-whatsapp` | `#25D366` | Sticky WhatsApp button |
| `--color-border` | `#D4CFC7` | Card borders, dividers |
| `--color-white` | `#FFFFFF` | Card surfaces, text on dark backgrounds |

**Logo Color Note:** The provided brand logos use a different palette from the page design — dark blue (#0D4F8B) for "TUSHAR", cyan (#00B4D8) for "TRADING COMPANY", golden yellow (#E5A830) for the gear, and leaf green (#6DAE3D) for the leaves. The page palette (deep green, amber, cream) was established from proposal materials before the logo was finalized. Two approaches are possible:

1. **Keep both** — the logo sits on the deep green header as an independent brand mark; the page palette stays green/amber. This is common in Indian retail branding where the logo and store signage use different palettes.
2. **Align the page to the logo** — shift the primary from deep green to dark blue, keep amber/golden as accent. This creates tighter brand cohesion.

**Decision: PENDING from client.** Build with approach 1 (current palette) for now. The logo's blue tones will contrast well against the deep green header. Switching to approach 2 later requires only updating CSS custom properties — no structural changes.

### Typography

| Role | Font | Weight | Size (Mobile) | Size (Desktop) |
|---|---|---|---|---|
| Display heading | Noto Sans Devanagari / Source Serif 4 | 700 | 28px | 48px |
| Section heading | Noto Sans Devanagari / Noto Sans | 700 | 22px | 32px |
| Sub-heading | Noto Sans Devanagari / Noto Sans | 600 | 18px | 24px |
| Body | Noto Sans Devanagari / Noto Sans | 400 | 16px | 18px |
| Caption / Label | Noto Sans Devanagari / Noto Sans | 400 | 14px | 14px |
| Price (large) | Noto Sans (numeric) | 700 | 24px | 28px |
| Button text | Noto Sans Devanagari / Noto Sans | 600 | 16px | 16px |

**Line height:** 1.5 for body text (important for Devanagari readability), 1.2 for headings.

### Spacing Scale

Based on an 8px grid: 4, 8, 12, 16, 24, 32, 48, 64, 96px.

### Border Radius

| Element | Radius |
|---|---|
| Buttons | 8px |
| Cards | 12px |
| Input fields | 8px |
| Pill selectors (variants) | 24px (full pill) |
| Avatar/icon circles | 50% |
| Modal | 16px top corners (mobile bottom sheet), 12px all corners (desktop) |

### Shadows

| Level | CSS | Usage |
|---|---|---|
| Subtle | `0 1px 3px rgba(0,0,0,0.08)` | Cards at rest |
| Medium | `0 4px 12px rgba(0,0,0,0.12)` | Cards on hover, sticky header |
| Elevated | `0 8px 24px rgba(0,0,0,0.16)` | Modals, product detail overlay |

### Interactive States

| State | Visual Change |
|---|---|
| Hover (desktop) | Subtle shadow increase + slight scale (1.01) |
| Active / Pressed | Scale down slightly (0.98) + darker shade |
| Focus | 2px amber outline (for keyboard navigation / accessibility) |
| Selected (variant pill) | Amber fill + white text |
| Disabled | 50% opacity + cursor: not-allowed |
| Loading | Pulsing placeholder skeleton |

### Iconography

- Style: Outlined, 2px stroke, rounded caps
- Size: 24px default, 32px for category icons, 48px for trust strip
- Format: Inline SVG (no icon font dependency)
- Color: Inherits from text color via `currentColor`

---

## 10. SEO & STRUCTURED DATA

### Meta Tags

```html
<title>Tushar Trading Company — Agricultural & Construction Material Dealer, Mohol, Solapur</title>
<meta name="description" content="Authorised dealer of KSB, Finolex Plasson, Swastik, Ultratech, Vicat, Polad & TATA. Pipes, drip irrigation, pumps, cement & steel in stock at Kamati, Mohol — on the Solapur–Pandharpur road. Ask a rate on WhatsApp.">
<meta name="keywords" content="drip irrigation dealer Mohol, pipe dealer Solapur, KSB pump dealer Solapur, cement dealer Mohol, Ultratech dealer, Finolex dealer, steel dealer Solapur, building material Kamati">
<meta name="robots" content="index, follow">
<link rel="canonical" href="https://[DOMAIN]/">
```

### Open Graph Tags

```html
<meta property="og:title" content="Tushar Trading Company — Mohol, Solapur">
<meta property="og:description" content="12+ authorised brands for agriculture & construction. Pumps, pipes, drip, cement, steel — in stock today.">
<meta property="og:image" content="https://[DOMAIN]/og-image.jpg">
<meta property="og:url" content="https://[DOMAIN]/">
<meta property="og:type" content="website">
<meta property="og:locale" content="mr_IN">
<meta property="og:locale:alternate" content="en_IN">
```

### Structured Data (JSON-LD)

```json
{
  "@context": "https://schema.org",
  "@type": "HardwareStore",
  "name": "Tushar Trading Company",
  "alternateName": "तुषार ट्रेडिंग कंपनी",
  "description": "Multi-brand dealership for agricultural and construction materials",
  "url": "https://[DOMAIN]/",
  "telephone": "+91-XXXXXXXXXX",
  "email": "tushartradingco10@gmail.com",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Kamati Budruk (Kamti)",
    "addressLocality": "Mohol",
    "addressRegion": "Maharashtra",
    "postalCode": "413213",
    "addressCountry": "IN"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "PENDING",
    "longitude": "PENDING"
  },
  "openingHours": "PENDING",
  "areaServed": [
    "Mohol", "Solapur", "Mangalwedha", "Sangola", "Pandharpur"
  ],
  "brand": [
    {"@type": "Brand", "name": "KSB"},
    {"@type": "Brand", "name": "Ultratech"},
    {"@type": "Brand", "name": "Finolex Plasson"},
    {"@type": "Brand", "name": "TATA"},
    {"@type": "Brand", "name": "Vicat"},
    {"@type": "Brand", "name": "Polad Steel"},
    {"@type": "Brand", "name": "Swastik Pipes"}
  ],
  "hasOfferCatalog": {
    "@type": "OfferCatalog",
    "name": "Agricultural & Construction Materials",
    "itemListElement": [
      {
        "@type": "OfferCatalog",
        "name": "Agriculture",
        "itemListElement": ["Water Pumps", "Pipes", "Drip Irrigation", "Sprinklers", "Filters", "Fittings"]
      },
      {
        "@type": "OfferCatalog",
        "name": "Construction",
        "itemListElement": ["Cement", "Steel", "Electricals", "Plumbing", "Hardware"]
      }
    ]
  }
}
```

### Target Search Phrases

**Roman script (primary search behavior):**
drip irrigation dealer Mohol, drip dealer Solapur, pipe dealer Mohol, PVC pipe dealer Solapur, cement dealer near me, cement shop Mohol, steel dealer Solapur, KSB pump dealer Solapur, Finolex dealer Mohol, pump repair Solapur, sprinkler dealer Mangalwedha, Ultratech dealer Mohol, building material Kamati

**Marathi script:**
ठिबक डीलर मोहोळ, पाईप दुकान सोलापूर, सिमेंट दुकान, पंप दुरुस्ती

---

## 11. PERFORMANCE BUDGET

| Resource | Budget | Strategy |
|---|---|---|
| HTML | < 50 KB | Semantic, minimal markup |
| CSS | < 30 KB | No framework; custom properties for theming |
| JavaScript | < 50 KB | Vanilla JS; no framework |
| Fonts (Devanagari + Latin) | < 80 KB | Subset, woff2, preload, font-display: swap |
| Hero image | < 80 KB | WebP, responsive srcset |
| Brand logos (12) | < 60 KB total | SVG or optimized PNG |
| Product images (per image) | < 30 KB | WebP, 400×400, lazy-loaded |
| Total initial load | < 350 KB | Before any product images |
| Total with above-fold images | < 500 KB | Including hero + visible brand logos |

### Loading Strategy

1. **Critical CSS inlined** in `<head>` — header, hero, above-fold styles
2. **Fonts preloaded** — Devanagari woff2 file
3. **Images lazy-loaded** — all images below the fold use `loading="lazy"` and `decoding="async"`
4. **Product images loaded on demand** — only when user opens a category
5. **No render-blocking JS** — all scripts deferred or loaded at end of body
6. **Service worker** (optional Phase 1.5) — cache static assets for repeat visits and offline address/phone access

---

## 12. ACCESSIBILITY REQUIREMENTS

| Requirement | Implementation |
|---|---|
| Touch targets | Minimum 44×44px for all interactive elements (buttons, links, checkboxes, variant pills) |
| Color contrast | All text meets WCAG AA (4.5:1 for body, 3:1 for large text). Verified: #16281E on #FBF9F4 = 14.8:1 ✓; #FFFFFF on #1B4332 = 12.1:1 ✓; #FFFFFF on #C0761A = 3.8:1 (use bold/large text) |
| Focus indicators | Visible 2px amber outline on all focusable elements |
| Reduced motion | Respect `prefers-reduced-motion` — disable all animations and transitions |
| Screen readers | Semantic HTML (nav, main, section, article, footer); ARIA labels on icon-only buttons; alt text on all images |
| Zoom | Page remains usable at 200% zoom; no horizontal scroll |
| Font size | Minimum 16px for body text (prevents iOS auto-zoom on input focus) |
| Form labels | All inputs have associated `<label>` elements, not just placeholder text |
| Error messages | Programmatically associated with inputs via `aria-describedby` |
| Language | `lang="mr"` or `lang="en"` on `<html>` element, updated on toggle |

---

## 13. ANALYTICS & TRACKING

### Events to Track

| Event | Trigger | Data |
|---|---|---|
| `onboarding_complete` | User submits onboarding modal | language, has_phone, has_consent |
| `onboarding_skip` | User skips onboarding | — |
| `language_toggle` | User switches language | from_lang, to_lang |
| `doorway_tap` | User taps Agriculture or Construction | category |
| `category_browse` | User opens a sub-category | category, sub_category |
| `product_view` | User opens a product detail card | product_id, brand, category |
| `variant_select` | User selects a size/length/weight variant | product_id, variant_type, variant_value |
| `whatsapp_click` | User taps any WhatsApp CTA | source_section, product_id (if applicable) |
| `call_click` | User taps any Call CTA | source_section |
| `directions_click` | User taps Get Directions | — |
| `pricelist_submit` | User submits price-list form | — |
| `scroll_depth` | User scrolls past section thresholds | section_name |

### Implementation

- Use a lightweight analytics library (Plausible or Umami — privacy-friendly, no cookie banner needed, < 1 KB script) OR Google Analytics 4 with minimal configuration
- All events fire via `data-event` attributes on interactive elements, handled by a single delegated event listener
- No personally identifiable information (PII) in analytics events — phone numbers are captured in the form backend, not in analytics

---

## 14. CONTENT EXCLUSIONS (HARD RULES)

The following must NEVER appear anywhere on the website. These are the business owner's explicit decisions and are non-negotiable.

| Exclusion | Reason |
|---|---|
| Cart, checkout, buy button, order button, payment | No e-commerce — this is a catalog, not a store |
| "Add to cart" or equivalent | Use "Ask on WhatsApp" instead |
| Credit, EMI, udhaar, loan, finance | No credit is offered; never raise the topic |
| Delivery fleet images, "our vehicles" | No fleet owned; delivery is arranged case-by-case |
| Pesticides, seeds, fertilisers | Not sold; not authorized; must not be implied |
| Subsidy facilitation claims | If government schemes are mentioned, information-only with official links; no claim of speed/influence |
| Owner's photo or personal profile | Owner stays off-camera |
| Yield, income, or outcome guarantees | No guarantees of any kind |
| Fake review counts or customer counts | No invented numbers |
| Years-in-business inflation | Business established 2025; do not exaggerate |
| Stock photography passed as real | Placeholders are acceptable; fake "real" photos are not |
| Price guarantees or "lowest price" claims | Prices are indicative; final rates at store |

---

## 15. PLACEHOLDERS & PENDING ITEMS

These items are awaiting client confirmation and must be resolved before or shortly after launch.

| Item | Status | Impact on Development |
|---|---|---|
| Domain name | Pending purchase | Use localhost/staging URL for development; update canonical URL before launch |
| WhatsApp Business number | Pending new SIM + API setup | Use placeholder `wa.me/91XXXXXXXXXX` in code; single variable to update |
| Phone number for calls | Pending decision | Use placeholder `tel:+91XXXXXXXXXX`; single variable |
| Store hours + weekly off | Pending | Show "Contact us for hours" until confirmed |
| Exact PIN code | Pending verification | Use 413213 (to verify) |
| GPS coordinates | Pending | Approximate from Google Maps; update when GBP confirmed |
| Logo / brand kit | **AVAILABLE** — English and Marathi logo images provided (gear-leaf icon with text). Both versions include blue text, golden gear, green leaves, and blue water drop. | Implement as two switchable `<img>` tags; see Section 6.2 for specs |
| Hero brand film | In production | Placeholder image; `<video>` element ready but hidden until file delivered |
| Photography (store, installations) | Shoot day pending | Placeholder cards with icons |
| Google Maps listing link | Pending GBP ownership transfer | Use coordinate-based directions link |
| Social media handles | Pending availability check | Omit social links until confirmed |
| Product catalog data (prices, variants) | Needs structured input from owner | Build with sample data; provide a simple JSON/spreadsheet template for the owner to fill |

### Product Data Template

The owner needs to provide product data in this format (spreadsheet or JSON):

```json
{
  "product_id": "AGR-PIPE-001",
  "category": "agriculture",
  "sub_category": "pipes",
  "brand": "Swastik Pipes",
  "name_mr": "PVC पाईप",
  "name_en": "PVC Pipe",
  "image": "swastik-pvc-pipe.webp",
  "variants": [
    {
      "type": "size",
      "options": [
        {"label": "½ inch", "price": 45, "unit": "per ft"},
        {"label": "¾ inch", "price": 65, "unit": "per ft"},
        {"label": "1 inch", "price": 95, "unit": "per ft"},
        {"label": "1½ inch", "price": 155, "unit": "per ft"},
        {"label": "2 inch", "price": 210, "unit": "per ft"}
      ]
    },
    {
      "type": "length",
      "options": [
        {"label": "10 ft", "multiplier": 10},
        {"label": "20 ft", "multiplier": 20}
      ]
    }
  ],
  "in_stock": true,
  "tags": ["ISI marked", "warranty"]
}
```

---

## 16. FUTURE SCOPE (PHASE 2 — NOT IN CURRENT BUILD)

These features are documented for future consideration but are explicitly OUT OF SCOPE for the initial build.

| Feature | Description | Priority |
|---|---|---|
| Service worker / PWA | Offline access to store address, phone, and cached product catalog | High |
| Seasonal banner system | Rotating content tied to agricultural calendar (Kharif, Rabi, summer) | Medium |
| WhatsApp catalog link | Link to WhatsApp Business product catalog from the website | Medium |
| Google Business Profile integration | Sync hours, reviews, and photos from GBP | Medium |
| Product comparison | Side-by-side comparison of similar products (e.g., pump models) | Low |
| Dark mode | Auto dark mode based on system preference for early morning/late evening use | Low |
| Voice search integration | Mic icon in search bar using Web Speech API for Marathi voice input | Low |
| Distance calculator | "Enter your village name → see how far we are" widget | Low |
| Subsidy information page | Government scheme info with links to mahadbt.maharashtra.gov.in | Low |
| SMS fallback | For users without WhatsApp (rare but possible) | Low |
| Multi-language expansion | Hindi support for construction contractor audience | Low |

---

## APPENDIX A: DEVELOPMENT CHECKLIST

### Pre-Launch

- [ ] All PENDING items resolved (phone, WhatsApp number, hours, coordinates)
- [ ] Product data populated (at least 20 representative products with real prices)
- [ ] Brand logos sourced from dealership materials (not downloaded from internet)
- [ ] All text reviewed by a native Marathi speaker
- [ ] Tested on 3+ mid-range Android devices over 3G/4G
- [ ] Lighthouse score: Performance > 90, Accessibility > 90, SEO > 90
- [ ] WhatsApp deep links tested on Android and iOS
- [ ] Google Maps directions link tested on Android and iOS
- [ ] Form submission tested end-to-end (name → Google Sheet → WhatsApp redirect)
- [ ] Meta tags and structured data validated (Google Rich Results Test)
- [ ] Cross-browser testing: Chrome Android, Samsung Internet, Safari iOS, Desktop Chrome
- [ ] Price disclaimer visible on every product card and in footer
- [ ] Content exclusion checklist reviewed (Section 14)
- [ ] No console errors or warnings
- [ ] HTTPS enabled
- [ ] Favicon and app icon set

### Post-Launch (Week 1)

- [ ] Google Search Console submitted and verified
- [ ] Google Business Profile updated with website URL
- [ ] Analytics tracking verified (all events firing correctly)
- [ ] Real product photos replacing placeholders (as shoot happens)
- [ ] WhatsApp response time baseline established
- [ ] First price-list leads captured and responded to

---

---

## APPENDIX B: COMPETITIVE REFERENCE — SHAH AGRO AGENCY

**Website:** [shahagroagency.com](https://www.shahagroagency.com/)
**Role:** Product catalog structure reference (NOT a design reference)

Shah Agro Agency (Tembhurni, Maharashtra) operates an English-language e-commerce site for agricultural products. Their product detail pages inform our catalog card design in these specific ways:

**What we adopt (adapted for no-e-commerce context):**
- **Key specifications strip** — Shah Agro shows weight, dimensions, material, and application as a compact spec grid on every product page. We adopt this layout for our product detail cards.
- **Related products strip** — Their "More Like" section shows 8–16 related items below the main product. We adopt this as a horizontal scrollable strip (4–8 items) to keep users browsing.
- **Product description with feature bullets** — Their structured description (short summary + feature checklist + application note) is effective. We adopt the same three-part structure.
- **Brand attribution on product cards** — Their products show the brand name clearly. We do the same with brand logo + name.
- **Category-based navigation** — Their menu structure (Water Pump, Drip Pipe and Fittings, PVC Fittings, etc.) maps closely to our agricultural sub-categories.

**What we deliberately DO NOT adopt:**
- E-commerce elements (cart, checkout, "Add to List" buttons, quantity selectors for ordering)
- English-only content (their site has no Marathi)
- Heavy page weight (their site loads slowly on rural connections)
- Stock photography or generic product images
- Login/account system
- Pricing without the "indicative rates" disclaimer

**Key difference in product card CTA:**
- Shah Agro: "Add to List" + quantity selector → cart → checkout
- Tushar Trading: "WhatsApp वर दर विचारा" → pre-filled WhatsApp message with product details → human conversation → offline purchase

---

*End of PRD — Version 1.1*
*This document should be treated as the single source of truth for the website build. Any changes to scope, features, or content boundaries require updating this document first.*
