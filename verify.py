"""Drive the real page in Chromium and check the Phase-6 acceptance list."""
import pathlib, re, sys
from urllib.parse import unquote
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows console is cp1252
URL = pathlib.Path(r"c:\Users\Admin\Documents\bibizbox workspace\Tushar trading company\Website\index.html").as_uri()
results, errors = [], []


def check(name, ok, detail=""):
    results.append((bool(ok), name, detail))


def tap(page, selector, nth=0):
    """Centre the element first - the sticky header overlaps anything Playwright
    scrolls flush to the top of the viewport."""
    loc = page.locator(selector).nth(nth)
    loc.evaluate("el => el.scrollIntoView({block: 'center'})")
    page.wait_for_timeout(150)
    loc.click()


def run(pw):
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    page = ctx.new_page()
    page.on("console", lambda m: errors.append(f"{m.type}: {m.text}") if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
    page.set_default_timeout(4000)
    page.goto(URL)
    page.wait_for_timeout(400)

    # --- 1. Marathi by default -------------------------------------------
    check("loads in Marathi by default", page.get_attribute("html", "data-lang") == "mr"
          and page.get_attribute("html", "lang") == "mr")

    # --- 2. Onboarding modal on first load -------------------------------
    modal = page.locator("#onboard")
    check("onboarding modal appears on first visit", modal.is_visible())

    # blocking validation
    page.click("#onboardForm button[type=submit]")
    check("onboarding blocks an empty submit", page.locator("#phoneField.has-error").count() == 1)
    page.fill("#obPhone", "98abc76543")
    check("phone strips non-digits", page.input_value("#obPhone") == "9876543")
    page.fill("#obPhone", "+91 98765 43210")
    check("phone drops a pasted +91 country code", page.input_value("#obPhone") == "9876543210",
          page.input_value("#obPhone"))
    page.fill("#obPhone", "09876543210")
    check("phone drops a pasted leading zero", page.input_value("#obPhone") == "9876543210",
          page.input_value("#obPhone"))
    page.fill("#obPhone", "98765432109999")
    check("phone caps at 10 digits", page.input_value("#obPhone") == "9876543210")

    # --- 3. Logo switches with language (inside the modal) ---------------
    mr_logo_vis = page.locator("#onboard img.onboard__logo.mr").is_visible()
    page.click('#onboard [data-set-lang="en"]')
    page.wait_for_timeout(120)
    en_logo_vis = page.locator("#onboard img.onboard__logo.en").is_visible()
    check("logo switches with language", mr_logo_vis and en_logo_vis
          and not page.locator("#onboard img.onboard__logo.mr").is_visible())
    check("html lang attribute follows the toggle", page.get_attribute("html", "lang") == "en")
    page.click('#onboard [data-set-lang="mr"]')

    # complete onboarding
    page.check("#obConsent")
    page.click("#onboardForm button[type=submit]")
    page.wait_for_timeout(400)
    check("onboarding closes after a valid submit", not modal.is_visible())

    # --- 4. Sticky FAB ----------------------------------------------------
    fab = page.locator(".fab")
    check("sticky WhatsApp button visible", fab.is_visible())

    # --- 5. Doorways open their catalogs ----------------------------------
    page.click('[data-door="agriculture"]')
    page.wait_for_timeout(500)
    check("agriculture doorway opens its catalog", page.locator("#agriculture").is_visible())
    check("agriculture hash is set", page.evaluate("location.hash") == "#agriculture")
    n_agri = page.locator('[data-products="agriculture"] .pcard').count()
    check("agriculture products render", n_agri >= 20, f"{n_agri} cards")

    page.click('[data-door="construction"]')
    page.wait_for_timeout(500)
    check("construction doorway opens its catalog", page.locator("#construction").is_visible())
    n_cons = page.locator('[data-products="construction"] .pcard').count()
    check("construction products render", n_cons >= 15, f"{n_cons} cards")

    # category filter
    tap(page, '[data-cats="agriculture"] [data-sub="pumps"]')
    page.wait_for_timeout(400)
    n_pumps = page.locator('[data-products="agriculture"] .pcard').count()
    check("category filter narrows the grid", n_pumps == 4, f"{n_pumps} pumps")
    tap(page, '[data-cats="agriculture"] [data-sub="pumps"]')
    page.wait_for_timeout(300)
    check("tapping the category again clears the filter",
          page.locator('[data-products="agriculture"] .pcard').count() == n_agri)

    # search
    page.fill('[data-search="agriculture"]', "ठिबक")
    page.wait_for_timeout(300)
    n_q = page.locator('[data-products="agriculture"] .pcard').count()
    check("search filters in Marathi", 0 < n_q < n_agri, f"{n_q} hits")
    page.fill('[data-search="agriculture"]', "KSB")
    page.wait_for_timeout(300)
    check("search filters by brand", page.locator('[data-products="agriculture"] .pcard').count() == 2)
    page.fill('[data-search="agriculture"]', "")
    page.wait_for_timeout(200)

    # --- 6. Product sheet + variants + pricing ----------------------------
    tap(page, '[data-products="agriculture"] .pcard:has-text("ठिबक लॅटरल") .pcard__img')
    page.wait_for_timeout(400)
    sheet = page.locator("#sheet")
    check("product card opens the detail sheet", sheet.is_visible())
    check("FAB hides while the sheet is open", not fab.is_visible())

    price_before = page.locator(".price__unit").inner_text()
    total_before = page.locator(".price__total").inner_text()
    page.click('.vpill:has-text("20mm")')
    page.wait_for_timeout(250)
    price_after = page.locator(".price__unit").inner_text()
    check("variant selection updates the unit price", price_before != price_after,
          f"{price_before.strip()} -> {price_after.strip()}")
    page.click('.vpill:has-text("500 m")')
    page.wait_for_timeout(250)
    check("variant selection updates the total", total_before != page.locator(".price__total").inner_text())

    # 500 m x Rs 4.80 = 2400
    check("total maths is right", "2,400" in page.locator(".price__total").inner_text(),
          page.locator(".price__total").inner_text().strip())
    check("indicative-price disclaimer shown with the price",
          "अंदाजे" in page.locator(".price__note").inner_text())

    # WhatsApp deep link
    href = page.get_attribute("#sheetWa", "href")
    msg = unquote(href.split("text=", 1)[1])
    check("WhatsApp link uses the placeholder number", href.startswith("https://wa.me/919999999999?text="))
    check("WhatsApp message carries the product", "ठिबक लॅटरल" in msg)
    check("WhatsApp message carries the brand", "Finolex Plasson" in msg)
    check("WhatsApp message carries the chosen variants", "20mm" in msg and "500 m" in msg)
    check("WhatsApp message carries the shown rate", "₹4.80" in msg and "₹2,400" in msg)
    check("WhatsApp message carries a source tag", "#product-AGR-DRIP-001" in msg)

    # language switch rebuilds the message in English
    page.click('#sheet [data-set-lang="en"]')
    page.wait_for_timeout(300)
    msg_en = unquote(page.get_attribute("#sheetWa", "href").split("text=", 1)[1])
    check("sheet follows the language toggle", "Hello, I need information about:" in msg_en)
    check("language is switchable from inside the sheet",
          page.locator('#sheet [data-set-lang="en"]').is_visible())
    page.click('#sheet [data-set-lang="mr"]')
    page.wait_for_timeout(250)

    # related products open their own sheet
    page.click(".related .rel >> nth=0")
    page.wait_for_timeout(350)
    check("related product opens its own sheet", sheet.is_visible())

    # --- 7. Sheet close routes -------------------------------------------
    page.keyboard.press("Escape")
    page.wait_for_timeout(300)
    check("Escape closes the sheet", not sheet.is_visible())

    tap(page, '[data-products="agriculture"] .pcard__cta')
    page.wait_for_timeout(300)
    page.click("[data-sheet-close]")
    page.wait_for_timeout(350)
    check("X button closes the sheet", not sheet.is_visible())

    tap(page, '[data-products="agriculture"] .pcard__cta')
    page.wait_for_timeout(300)
    page.go_back()
    page.wait_for_timeout(350)
    check("browser/gesture back closes the sheet, not the page",
          not sheet.is_visible() and page.locator("#agriculture").count() == 1)

    # --- 8. Out-of-stock wording -----------------------------------------
    page.fill('[data-search="construction"]', "स्विच")
    page.wait_for_timeout(300)
    cta = page.locator('[data-products="construction"] .pcard__cta').first.inner_text()
    check("out-of-stock CTA asks about availability", "उपलब्धता" in cta, cta.strip())
    page.fill('[data-search="construction"]', "")

    # --- 9. Price-list form ----------------------------------------------
    check("price-list phone pre-filled from onboarding",
          page.input_value("#plPhone") == "9876543210")
    tap(page, "#priceForm button[type=submit]")
    page.wait_for_timeout(200)
    check("price-list blocks a missing name", page.locator("#plNameField.has-error").count() == 1)

    # --- 10. Touch targets ------------------------------------------------
    small = page.evaluate("""() => {
      const sel = 'button, a.btn, .vpill, .langtoggle__btn, .fab, input[type=checkbox], .cat, .pcard__cta';
      return [...document.querySelectorAll(sel)].filter(el => {
        // A checkbox's real tap target is the label wrapping it.
        const t = el.type === 'checkbox' ? (el.closest('label') || el) : el;
        const r = t.getBoundingClientRect();
        return r.width > 0 && r.height > 0 && (r.height < 44 || r.width < 44);
      }).map(el => (el.className||el.tagName) + ' ' +
             Math.round(el.getBoundingClientRect().width) + 'x' +
             Math.round(el.getBoundingClientRect().height));
    }""")
    check("all visible tap targets >= 44px", not small, "; ".join(small[:6]))

    # --- 11. Bilingual completeness --------------------------------------
    orphans = page.evaluate("""() => {
      const out = [];
      document.querySelectorAll('.mr').forEach(el => {
        const p = el.parentElement;
        if (p && !p.querySelector(':scope > .en')) out.push(p.className + ' :: ' + el.textContent.trim().slice(0,40));
      });
      document.querySelectorAll('.en').forEach(el => {
        const p = el.parentElement;
        if (p && !p.querySelector(':scope > .mr')) out.push(p.className + ' :: ' + el.textContent.trim().slice(0,40));
      });
      return out;
    }""")
    check("every .mr string has an .en sibling and vice versa", not orphans, "; ".join(orphans[:5]))

    # --- 12. Responsive: no horizontal scroll -----------------------------
    for w in (360, 390, 768, 1024, 1440):
        page.set_viewport_size({"width": w, "height": 900})
        page.wait_for_timeout(250)
        over = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        check(f"no horizontal scroll at {w}px", over <= 1, f"overflow {over}px")

    # --- 13. Language preference persists ---------------------------------
    page.click('.langtoggle [data-set-lang="en"]')
    page.wait_for_timeout(200)
    page.reload()
    page.wait_for_timeout(400)
    check("language preference persists across reload", page.get_attribute("html", "data-lang") == "en")
    check("onboarding does not reappear on a return visit",
          not page.locator("#onboard").is_visible())

    # --- 14. Excluded content --------------------------------------------
    body = page.inner_text("body").lower()
    # Word boundaries matter: "chemicals" contains "emi", "cement" contains "men".
    banned = [w for w in ["add to cart", "checkout", "buy now", "order now", "emi",
                          "udhaar", "pesticide", "fertiliser", "fertilizer", "loan",
                          "add to list", "our vehicles"]
              if re.search(r"" + re.escape(w) + r"", body)]
    check("no excluded commerce/credit wording rendered", not banned, ", ".join(banned))

    # --- 15. Structured data ---------------------------------------------
    import json
    ld = page.evaluate("document.querySelector('script[type=\"application/ld+json\"]').textContent")
    try:
        data = json.loads(ld)
        check("JSON-LD parses", True)
        check("JSON-LD lists all 12 brands", len(data["brand"]) == 12, str(len(data["brand"])))
        check("JSON-LD carries no placeholder NAP",
              "telephone" not in data and "geo" not in data)
    except Exception as e:
        check("JSON-LD parses", False, str(e))

    br.close()


with sync_playwright() as pw:
    try:
        run(pw)
    except Exception as exc:
        check("suite ran to completion", False, str(exc).split("\n")[0][:160])

ok = sum(1 for r in results if r[0])
print(f"\n{'=' * 66}\n  VERIFICATION: {ok}/{len(results)} passed\n{'=' * 66}")
for good, name, detail in results:
    print(("  PASS  " if good else "  FAIL  ") + name + (f"   [{detail}]" if detail else ""))
real = [e for e in errors if "favicon" not in e.lower()]
print("\nconsole errors: " + (str(real) if real else "none"))
sys.exit(0 if ok == len(results) else 1)
