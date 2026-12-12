---
title: Bookmarks, newsletters, and research setup
type: guide
status: active
---

# Bookmarks, newsletters, and research setup

This guide describes manual steps and possible integrations; no automated source hookup is included or verified in this release.

Connect one source at a time to your private personal second brain. Use one synthetic or authorized item to verify the destination before broadening the read. An approved connector is optional for each source. Keep tokens and session state in the connector's credential store and keep raw exports, import state, and logs outside the vault.

## X bookmarks

1. For a manual first run, open your own Bookmarks in X, open one saved post, copy its permalink, and add a sentence about why you saved it. Put this in `inbox/` or attach it to a dated note in `research/` if you already have a question.
2. For recurring reads, choose a tool approved for your account that uses the official X API. Use a developer app with user-context OAuth 2.0 PKCE and the `bookmark.read`, `tweet.read`, and `users.read` scopes. Call `GET /2/users/{id}/bookmarks` for the consenting account. Confirm endpoint access and usage in your developer account before pulling pages. Use the provider's pagination and keep write scopes out of the setup. [X Bookmarks API](https://docs.x.com/x-api/posts/bookmarks/introduction), [X authentication and scopes](https://docs.x.com/fundamentals/authentication/guides/v2-authentication-mapping).
3. Key items by X post ID, including links copied by hand. Save only the permalink and your research context. Record completed pages and seen IDs in private state, rescan a bounded recent range on later runs, and keep a separate backfill checkpoint if you have older pages to cover. If the token expires, rate limits intervene, or your app cannot read bookmarks, keep the completed state and resume the affected pages after access recovers, or continue by copying permitted links manually.

**Verify locally.** Enter `https://example.invalid/x/status/example-001` twice as the same synthetic post. You should have one capture with its source and reason for keeping it. A second capture means the item key needs fixing before you enable a recurring read.

## Instagram posts and reels

1. In Instagram, open one saved post or reel you can view. Use **Copy link** where offered or copy the post permalink from its browser page. Remove tracking parameters if the permalink still identifies the same item. Keep the link and your own short takeaway in `inbox/` or a research note. Keep restricted items private and use a source link only where appropriate for the destination.
2. For automation, use an approved Meta integration only for content its documented account type, permissions, and endpoints can read. The Instagram API with Instagram Login serves professional business and creator accounts. Its documented professional access does not establish access to a personal saved collection or arbitrary private reels. If an item is blocked or absent, keep the manual entry or record that the source is unavailable. Use supported access and leave login challenges to the account owner. [Meta Instagram API with Instagram Login](https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login).
3. Reuse the same capture for the same canonical permalink or media ID. Store seen IDs privately if you use a connector. If a source becomes unavailable, mark the existing note accordingly and keep its history. Resume with the same keys after approved access is restored.

**Reels setup placeholder.** A teammate's reels path was reported without a reproducible recipe. The connector, permission and verified procedure are pending. Start with manual links and your own notes. Automated transcription of reels, videos, and posts is outside this setup.

**Verify locally.** Capture `https://example.invalid/instagram/reel/example-001` twice, once with a synthetic tracking query. You should get one entry with a short takeaway and the clean source link. A simulated access denial should produce an unavailable-source note or status and no imported media.

## Gmail newsletters

1. Choose the publications and date range first. In Gmail, label matching messages with a dedicated label, for example `brain-newsletters`, and check a short date-range search for unrelated mail. Start manually by opening one selected issue and recording the publication, issue date, publisher archive link if available, and your own takeaway. Use an authenticated message link only in your private brain when there is no suitable publisher link.
2. For recurring reads, use an approved Gmail connector or follow Google's OAuth setup with the `https://www.googleapis.com/auth/gmail.readonly` scope. That scope can read the whole mailbox. List message IDs with `users.messages.list` for `me`, using `labelIds` for the selected label and `q` for the date range and allowed senders. For example, use `after:2000/01/01 before:2000/02/01 from:<approved-sender>` with your own bounds and sender. Follow `nextPageToken` and call `users.messages.get` only for the selected IDs, confirming the publication before saving. [Gmail OAuth setup](https://developers.google.com/workspace/gmail/api/quickstart/python), [List messages](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/list), [Get message](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/get).
3. Store only a curated issue entry. Strip personal sender details, recipient fields, signatures, quoted threads, tracking links, unsubscribe tokens, and attachments. Use the Gmail message ID as the private retry key. Use the canonical publisher issue URL, when present, to match manual entries or copies of the same issue. Keep a completed date range and seen-ID map outside the vault. Rescan a short overlap to catch recently labeled mail and reopen only the affected window after a failed run. If the authorization or query is unavailable, continue with selected issues by hand.

**Verify locally.** Use a synthetic allowed issue and a synthetic out-of-scope message. Import the allowed issue twice, once as a manual entry using its publisher URL. Expect one clean issue entry and no entry for the other message. If the run brings in unrelated mail or personal headers, stop and fix the filter or trimming before continuing.

## Research destinations

1. Pick the question your research should answer. Send untriaged links to `inbox/`. For an investigation, copy the [research note template](../templates/research-note.md) into `research/YYYY-MM-DD-subject.md` using the date you recorded the research.
2. Add the bottom line, findings, uncertainty, and sources. For each source, include its title, original link or authorized pointer, and the relevant date. Explain which claim the source supports. For example, a draft named `2000-01-01-example-reading.md` could link to `https://example.invalid/research/example-001` and carry `status: example`.
3. Search by question and canonical source before creating a note. Add updated findings to the existing investigation when it answers the same question. Date any changed conclusion and keep the prior finding. Use a new dated note for a different question. Keep private or restricted source details within their intended access scope.

**Verify locally.** Create the synthetic dated note, add the same source twice, and keep a single source entry. Run `python3 scripts/check_links.py` for vault links. Check the source pointer separately because the command checks internal links. If a source is missing or inaccessible, mark the limitation and leave the claim tentative until you have evidence.

The [optional nightly librarian](../CRON.md) files notes already in `inbox/`. Run your source captures independently and only file entries you permitted into the vault.
