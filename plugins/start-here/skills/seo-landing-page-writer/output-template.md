# Output template

Use this layout for every page. Fill each field or move it to Open questions.

```
PAGE: <working name>
TARGET KEYWORD: <keyword> (<volume>/mo, or "volume unverified")
SUPPORTING TERMS: <term>, <term>, <term>

URL SLUG: /pages/<slug>
TITLE TAG (<60 chars): <title>
META DESCRIPTION (140-155 chars): <meta>
H1: <h1>

--- HERO ---
Headline: <h1 again or a variant>
Subhead: <who it's for + the main benefit + one concrete detail>
Price line: <from $X / tiers at $X, $Y, $Z>
Primary button: <action text> -> <destination>
Proof strip: <star rating + review count, or a short testimonial, or a credential>

--- OFFER / TIERS ---
<Tier name> | <what's included> | <price> | <who it's best for>
(3 tiers. Mark the one you want most people to pick.)

--- PROOF ---
<2-3 testimonials, verbatim, with name/company if the user approved it>
<credentials, programs, numbers the user supplied>

--- HOW IT WORKS ---
1. <step>
2. <step>
3. <step>
<lead time, minimums, shipping cutoff>

--- FAQ ---
## <question a buyer actually asks>
<answer in the first sentence. Then detail.>
(5-8 questions)

--- FINAL CTA ---
<one line + button>

--- SCHEMA (JSON-LD) ---
<script type="application/ld+json">
{ ... FAQPage ... }
</script>
<script type="application/ld+json">
{ ... Product / ItemList / LocalBusiness, only if real values exist ... }
</script>

--- IMAGES ---
<file or description> | alt: <alt text>

--- INTERNAL LINKS ---
<anchor text> -> <URL>

--- OPEN QUESTIONS FOR THE OWNER ---
[ ] <missing fact>
```

## Using it in Claude.ai without installing a skill

Paste this into a new chat, then attach your transcript, competitor research, and product list:

> Use the SEO landing page writer method below. Target keyword: ___. Page job: ___. Platform: Shopify. Write the full page using only facts from my attachments, and list anything missing under Open questions.
>
> (paste the contents of SKILL.md here)
