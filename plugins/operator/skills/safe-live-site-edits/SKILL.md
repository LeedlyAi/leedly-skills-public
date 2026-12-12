---
name: safe-live-site-edits
description: Guardrails for changing a live website, especially WordPress. Back up before the edit, log the before-values, make the change, verify it on the live page as a visitor sees it, and pass a done gate before marking the work complete. Use when the user says "edit the live site", "change the menu", "update the footer", "search and replace", "bulk edit", "import redirects", "update plugins", "fix this on the site", "is it done", "mark it done", "close the task", or before any change to a production site's templates, menus, database, plugins, or code.
metadata:
  version: 1.0.0
  updated: 2026-10-16
  author: Leedly
  credit: "Original SOPs by Ari Villa"
  license: MIT
---

# Safe live-site edits

Every change to a production site can be undone, and every "done" is proven on the live page.

The work is finished when three things are true: a backup or before-value record exists that would let someone reverse the change, the live page shows the new state to a normal visitor, and the evidence is written where the next person will look (the task, ticket, or change log).

## Part 1: Backup first

No live edit starts until a fresh backup of that site exists and someone has confirmed it in writing.

**Why:** sitewide changes (menus, a theme-builder footer, a bulk search-and-replace on the posts table) are hard to reverse by hand. On a real run, an agent correctly stopped mid-task because no backup could be confirmed and the site had no backup plugin. The host backup was the only safety net.

### What counts as a live edit

Menus, header/footer/body templates in a theme builder (Divi, Elementor, block themes), mega menu items, global modules, library layouts that pages reuse, any bulk database edit (Better Search Replace and similar), redirect imports, plugin or theme installs and updates, `functions.php`, and code snippets.

Editing an unscheduled draft does not need a backup.

### How to get the backup

Pick the first route that applies.

1. **Host backup (full files and database).** Most managed hosts have a "Create backup" button in their control panel (SiteGround Site Tools, WP Engine, Kinsta, Cloudways). Name it `pre-<task>-<date>`, wait until it appears in the list, and screenshot it. If the host screen differs from what you expect, trust the screen. An agent cannot do this step if it requires logging into the host: agents never enter passwords. Ask the site owner to make it and confirm.
2. **Jetpack Backup or a similar service an agent can trigger through an authorized connector.** Confirm the service is active on that site first. Trigger the backup, confirm it appears, and record its ID or timestamp.
3. **Nobody on your side can reach hosting.** Ask the site owner for a collaborator invite, or ask them to make the backup and send a screenshot. Slow access is not a reason to skip the backup.
4. **No backup option exists at all.** Installing a backup plugin is itself a change to someone's site. Do it only with the site owner's yes.

### Staged copy: a stand-in for single-template edits only

For one template or menu piece, a staged copy plus an export counts as the backup, so small edits don't wait on hosting access.

| Change | Stand-in |
|---|---|
| Theme-builder header, footer, or body template | Export all templates and save the file. Duplicate the template, edit the copy, enable the copy, disable the original. Rollback: re-enable the original. |
| A mega menu item stored as its own post | Duplicate it, edit the copy, point the menu item at the copy. Rollback: point it back. |
| A few menu links, or one page or post | Write the old values down first. WordPress revisions cover posts and pages. |

Before leaving, check that only one copy of a swapped template is enabled (two enabled footers render twice).

A staged copy does not protect bulk database changes: search-and-replace, redirect imports, plugin or theme changes, code snippets. Those need the full backup, or the work happens post by post in the editor where revisions apply.

## Part 2: Log before you change

Write the old values down before touching anything: old URL, old text, which module or menu item, post ID, old setting. Put them in the task or a `changes.md` next to whatever script made the change.

**Why:** a before-value lets you undo one change in a minute. Without it, the only undo is a full restore that also wipes every other change made since the backup.

For bulk edits, dry run first and check the match count is what you expected. A search-and-replace that matches 4,000 rows when you expected 40 is a wrong pattern.

## Part 3: Verify on the live page

After the change, purge every cache layer (host cache, caching plugin, CDN). Then load the production URL the way a visitor does and confirm the new state is there and the old state is gone.

**Why:** an API or editor returning "saved" proves the database accepted a value. It does not prove the page shows it. SEO plugins override page fields, caches serve the old version, and templates can render a different field than the one you edited. On a real run, a title write "succeeded" in the API while the live `<title>` was unchanged.

- Use `curl` or a browser on the exact production URL.
- **Do not add a cache-busting query string.** Redirect rules and edge caches react to query strings, so a cache-busted fetch can pass while real visitors still get the old page. If a check fails only because of cache, purge and re-run.
- For redirects, check the final URL and status code, not just that the old URL no longer 404s.

## Part 4: The done gate

Work moves to Done only after a check against the live destination passes, and that check's output is pasted on the task.

**Why:** tasks got closed off a scheduler status, a log line, or a sub-agent reporting "N of N succeeded," and the live site said otherwise. This happened across several sites in the same month before the gate existed.

1. **Read the definition of done.** Turn every clause into a check. A clause you cannot check is not met. Say so and leave the work in progress.
2. **Run the checks.** Typical ones:
   - Page text: live URL contains the new text and does not contain the old text.
   - Redirect: old URL lands on the expected final URL with a 301.
   - Indexable: no `noindex` in the meta robots tag or `X-Robots-Tag` header.
   - Code change: the pull request is merged. An open PR is not done.
3. **All checks pass:** paste the evidence (URL, what was checked, result, timestamp) on the task, then mark it done.
4. **Any check fails:** the work stays in progress. Say what failed.

### What a script can't check

Google Business Profile posts, social schedulers, Search Console indexing requests, ad-platform settings, and anything behind a login or bot wall need a human look or a screenshot. The done note names the source, what was seen, and the date. "Done on the owner's word" is allowed only if the note says exactly that.

A scheduled post is not a live post. Count what is published, not what is queued.

## Hard rules, together

- No live edit without a confirmed backup or an accepted staged copy. Why: the undo has to exist before the mistake does.
- Agents never enter hosting or site passwords. Why: credentials in an agent transcript are credentials leaked. A human does any step that needs a login.
- Respect the permission layer. If the host or tool blocks an action, stop and tell the user what access is needed. Never route around a block with a different tool.
- Nothing is done until the live page proves it. Why: "saved" and "live" are different states, and clients only see the live one.
