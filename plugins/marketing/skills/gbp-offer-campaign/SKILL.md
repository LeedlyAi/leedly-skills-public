---
name: gbp-offer-campaign
description: Launch a native Google Business Profile Offer post end to end, with confirmed terms, start and end dates, fine print, a redemption link, an offer image, and a matching landing page with UTM tracking. Builds everything as drafts and hands the final publish to the business owner. Use when the user says "GBP offer", "Google offer post", "run a promotion on Google", "Google Business Profile promotion", "limited-time offer on Maps", "new customer special", "offer landing page", "coupon on Google", or wants to rotate several time-boxed offers on a profile.
metadata:
  version: 1.0.0
  updated: 2026-10-16
  author: Leedly
  credit: "Original SOP by Ari Villa"
  license: MIT
---

# GBP offer campaign

Put a real Google "Offer" post on a business profile, with dates, terms, an image, and a redeem link that lands on a matching page, without ever publishing a price or fine print the owner hasn't confirmed.

The campaign is done when the Offer post is live on the profile, its redeem link returns 200 and lands on the published offer page, the page and post say the same thing, and the UTM link shows up in analytics.

A native Offer post is different from a regular update post. It has a start and end date (Google hides it outside that window) and a Terms section. Use this skill for time-boxed promotions. Regular weekly posting is a separate job.

## Hard rule: the owner says yes before anything goes live

Nothing publishes to the live profile or the live site without the business owner's explicit yes on the final terms.

**Why:** an offer is a public promise of a price. A wrong number, a missing "new customers only," or a missing expiration date becomes something a customer can hold the business to. The Offer editor also has no safe draft state (see below), so "I'll fix it later" means it goes live wrong.

## Before you start: confirm in writing

1. **The offer terms.** What it is, the exact dollar figure or bundle, which locations it applies to, the start and end dates, and the fine print (new customers only, cannot be combined with other offers, expiration date, any industry-required disclaimer). If any number is unconfirmed, follow "Unconfirmed offers" below.
2. **Who signs off.** For a business with several decision makers, get the owner's approval, not only the day-to-day contact's. Pricing is the owner's call.

## Steps

### 1. Build the landing page as a draft

On the business's site (WordPress, Shopify, Webflow), create a draft page:

- **The offer is the H1**, first thing on the page. A sub-headline for the secondary detail (free consult, free estimate).
- A short "what's included" list.
- A CTA button to the real booking or intake page.
- Fine print at the bottom: new customers only, cannot combine, the expiration date, and any industry line (healthcare and dental need a no-guaranteed-outcome line). If the owner hasn't confirmed exact wording, use a safe default and flag it for sign-off.
- Every link from the Offer post to this page carries UTM parameters: `?utm_source=google&utm_medium=gbp&utm_campaign=offer-<n>-<shortname>`.

Leave it in draft until the terms are approved.

### 2. Make the offer image

Generate or design a clean promo graphic: the offer headline as bold text, a short subline, and a simple generic illustration for the industry.

- **No logos or wordmarks unless the owner supplies the real file.** Why: image models invent logos that look almost right, and a wrong logo on a public post looks like a scam.
- No real people, no invented photos of the business.
- **Read the text in the finished image.** AI image generators misspell and garble text often. Check it says exactly what the offer says.

### 3. Build the Offer post in Google Business Profile

Most third-party social schedulers can post a regular update with a button but can't set an Offer's coupon code, terms, or date range. Build a native Offer by hand in Google:

1. Signed in to the account that manages the profile, search the business name on Google, open the profile's **Posts** panel, choose **Add post**, then **Offer**.
2. Fill in title, description, start date, and end date.
3. Expand **Add more details** and add **Terms** and **Link to redeem offer** (the landing page URL with UTMs).
4. Stop. Do not click Post until the owner confirms the final terms.

**Use the calendar picker for dates.** Typing a date into the field shows the value but fails validation with "Start/End date is required" on save.

### 4. Attach the image: a human step

The image upload opens the operating system's file picker, and the post dialog is often invisible to browser-automation accessibility trees, so an agent can't reliably target the upload. Hand the image file to the owner or the person running the browser. They attach it and click Post after their final read.

### 5. Publish the landing page

Publish the page right before or right after the Offer post goes live. The redeem link points straight at it, so a live post with a draft page is a dead end. Verify on the live URL: `curl -o /dev/null -w "%{http_code}" <url>` should return 200, and the page should show the confirmed terms. Follow the `safe-live-site-edits` skill for the verify step.

### 6. Several offers in rotation

Set sequential, non-overlapping date ranges (offer 2 starts the day offer 1 ends) unless the owner wants them running together. Do the date math before building anything. Changing dates later means reopening each post and resetting both dates.

## Unconfirmed offers

If any figure in an offer isn't confirmed (a price, a monthly payment, a rate), do not build it as a native Offer post. The editor has no safe save-as-draft: a post either goes live (and shows on its start date whether or not anyone fixed the placeholder) or the work is lost when you leave the page.

Instead:

- Build the landing page as a draft with the placeholder marked in the body: "DRAFT, NOT READY TO PUBLISH, figure unconfirmed."
- If you use a scheduler, save a matching post there as a draft only, labeled "Needs owner confirmation."
- Leave Google Business Profile untouched until the number is confirmed, then run steps 3 to 5.

## Known quirks

- **Editing a live Offer sends it back to "Pending" review.** Expected. It clears on its own.
- **Driving two posts in two browser tabs at once fails.** Automation can only see and click reliably in the foreground tab. Finish one post before starting the next.
- **The browser looks signed out for no reason.** Check that the automation is connected to the right browser on the right machine before assuming a re-login is needed. A stale connection to another device looks identical to a signed-out session.

## Output

Report back with: the draft page URL, the image file, the exact post text (title, description, dates, terms, redeem link), what is waiting on the owner, and, after launch, the live check results for both the post and the page.
