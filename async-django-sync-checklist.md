# async-django sync checklist

Tracking cherry-picks from `django/django:main` into `Mathias206/async-django:native-async-orm`.
Base range: `main..upstream/main` (46 commits).

## Legend

- `✅` — cherry-picked cleanly / safe
- `⚠️` — needs review/adaptation before picking
- `⏸️` — skipped (irrelevant or conflicts too deeply)
- `⬜` — pending review

## Commits

- [x] `d80ef32eb9` — Fixed #37128 -- Doc'd setUpTestData as test speed up.  
  Status: ✅ cherry-picked. Docs only, no local changes.
- [x] `63ff1142b2` — Fixed password hashing anchor link for references.  
  Status: ✅ cherry-picked. Docs only, no local changes.
- [x] `cd385e6b8c` — Fixed #31317 -- Avoided crash in CreateModel with unique_together and AlterUniqueTogether.  
  Status: ✅ cherry-picked. Schema migration fix, no local changes in affected files.
- [x] `d1f3c2bcec` — Fixed typo in section "Configuring email" in docs/topics/email.txt.  
  Status: ✅ cherry-picked. Docs only.
- [x] `967643959f` — Fixed #37157 -- Doc'd usage of sphinx-autobuild for documentation auto-reloading.  
  Status: ✅ cherry-picked. Docs only.
- [x] `d0378e181e` — Fixed #37169, Refs #36437 -- Replaced text-based selector in a selenium test.  
  Status: ✅ cherry-picked. Test-only fix.
- [x] `125e337a4c` — Removed selenium<4.44.0 version pin.  
  Status: ✅ cherry-picked. Requirements only.
- [x] `f89101088a` — Fixed #37163 -- Optimized @user_passes_test async checking.  
  Status: ✅ cherry-picked. Auth decorator optimization, no local changes.
- [x] `b3af3404b1` — Refs #37142 -- Removed docs for django.utils.warnings.django_file_prefixes().  
  Status: ✅ cherry-picked. Docs only.
- [x] `13107fa2b2` — Fixed #36881 -- Corrected documentation for ModelAdmin.search_fields.  
  Status: ✅ cherry-picked. Docs only.
- [x] `b5b53afa29` — Refs #36532 -- Optimized CSP decorator async checking.  
  Status: ✅ cherry-picked. CSP decorator optimization, no local changes.
- [x] `0943448630` — Fixed #37152 -- Raised ValueError when Bcc is used in EmailMessage headers.  
  Status: ✅ cherry-picked. Core mail fix, applied cleanly.
- [x] `14988f14d9` — Fixed #37176 -- Made Action importable from django.contrib.admin.  
  Status: ✅ cherry-picked. Admin export addition.
- [x] `f3e66a32a3` — Refs #37139 -- Renamed helper inside _is_pk_set().  
  Status: ✅ cherry-picked. Applied cleanly despite local base.py changes.
- [x] `5c71977dad` — Refs #34118 -- Removed further asgiref coroutine detection shims in tests.  
  Status: ✅ cherry-picked. Test-only import change.
- [x] `c37cc705e2` — Refs #36905 -- Added missing deprecation note for safe parameter of JSONResponse.  
  Status: ✅ cherry-picked. Docs only.
- [x] `e452715686` — Refs #36593 -- Added missing deprecation note for select_related() with no arguments.  
  Status: ✅ cherry-picked. Docs only.
- [x] `cf889381ff` — Refs CVE-2026-6873 -- Moved deprecation note for SIGNED_COOKIE_LEGACY_SALT_FALLBACK.  
  Status: ✅ cherry-picked. Docs only.
- [x] `07394506a7` — Added test for updating a model instance with a db_default.  
  Status: ✅ cherry-picked. Test-only addition.
- [x] `ca5746b868` — Fixed #37143 -- Added missing chunk_size=None check to QuerySet.aiterator().  
  Status: ✅ **ADAPTED AND APPLIED**.  
  Adaptation: Ported upstream logic into the native async `aiterator(self, session, chunk_size=None)` implementation. Adds `RemovedInDjango71Warning` when `prefetch_related()` is used without `chunk_size`, falls back to `chunk_size=2000`, and uses `aprefetch_related_objects()` to support prefetching in the async path. Updated docs and async tests for the explicit-session API.
- [x] `aa0efc9e22` — Fixed #37146 -- Improved new-user experience of README's Trac link.  
  Status: ✅ cherry-picked. README/AUTHORS only.
- [x] `77d0c9d549` — Fixed #37168 -- Made admin display database defaults as empty values.  
  Status: ✅ cherry-picked. Admin utils fix, no local changes.
- [x] `189c2d2ce5` — Fixed #37164 -- Supported subclasses’ _get_lines() in jsonl Deserializer.  
  Status: ✅ cherry-picked. Serializer fix, no local changes.
- [x] `e877e2105c` — Refs #373 -- Updated FAQ page with partial composite primary key support.  
  Status: ✅ cherry-picked. Docs only.
- [x] `f2f522893f` — Added CI workflow to expand geospatial library version coverage.  
  Status: ✅ cherry-picked. CI workflow only.
- [x] `2c5e4af3cc` — Fixed #37165 -- Updated Async Support topics doc.  
  Status: ✅ cherry-picked. Docs only, but content describes sync-to-async approach and will need rewrite to document native async ORM later.
- [x] `b461519bf5` — Refs #36560, CVE-2026-35193 -- Recognized qualified cache-control directives.  
  Status: ✅ cherry-picked. Security fix, no local changes.
- [x] `7903ee10bc` — Refs #32785 -- Fixed Sphinx reference in release note.  
  Status: ✅ cherry-picked. Docs only, applied cleanly.
- [x] `99a14b6be8` — Fixed #37161 -- Warned via system check on missing "default" entry in MAILERS setting.  
  Status: ✅ cherry-picked. New mail system check, applied cleanly.
- [x] `61e078ecab` — Fixed #37166 -- Added deploy system check for dev-only 'default' MAILERS.  
  Status: ✅ cherry-picked. Follow-up to mail check, applied cleanly.
- [x] `56050acb96` — Fixed #37170 -- Applied the no-argument form of sensitive_post_parameters to MultiValueDict.  
  Status: ✅ cherry-picked. Debug view fix, applied cleanly.
- [x] `d01aaa5b1c` — Removed additional versionchanged notices for 6.0.  
  Status: ✅ cherry-picked. Docs cleanup.
- [x] `420b4f5b01` — Relaxed StringAgg assertions to account for the lack of order_by.  
  Status: ✅ cherry-picked. Test-only change.
- [x] `65acb3cc2e` — Fixed #37101 -- Used netstring delimiter between vary on headers for cached pages.  
  Status: ✅ cherry-picked. Cache key fix, applied cleanly.
- [x] `8acd000725` — Fixed #37174 -- Used netstring delimiter between vary on arguments for cached template fragments.  
  Status: ✅ cherry-picked. Template fragment cache fix, no conflicts.
- [x] `02f94d2a89` — Refs #37101, #37174 -- Added release note for cache misses when varying on arguments.  
  Status: ✅ cherry-picked. Release note only.
- [x] `0383d12ea3` — Refs #37174 -- Doc'd that args to the {% cache %} tag are stringified.  
  Status: ✅ cherry-picked. Docs only.
- [x] `9dce456105` — Refs #35870 -- Mentioned transitional setting in BLANK_CHOICE_DASH release note.  
  Status: ✅ cherry-picked. Docs only.
- [x] `67c407585c` — Fixed #37183 -- Prevented writing control characters into XML attributes.  
  Status: ✅ cherry-picked. XML utility fix, no local changes.
- [x] `b3a4ce3695` — Refs #35514 -- Added migration guide link to `AdminEmailHandler` deprecation note.  
  Status: ✅ cherry-picked. Docs only.
- [x] `8013cf61c6` — Refs #36984 -- Preserved translator comment on separator string.  
  Status: ✅ cherry-picked. Admin i18n comment fix.
- [x] `01c3cceca1` — Replaced the defunct pgp.mit.edu keyserver with GitHub for key import.  
  Status: ✅ cherry-picked. Release docs/script only.
- [x] `93a1751f2f` — Avoided breaking sha1sum verification in the generated checksum.txt file.  
  Status: ✅ cherry-picked. Release script fix, applied cleanly.
- [x] `f7cb1e1bbb` — Removed hardcoded pks in many tests.  
  Status: ✅ cherry-picked. Test-only refactor, applied cleanly.
- [x] `d5797ae57d` — Refs #37188 -- Used a more realistic --ignore in compilemessages example.  
  Status: ✅ cherry-picked. Docs only.
- [x] `99672c672a` — Refs #36593, #37187 -- Avoided spurious select_related() warning in ModelAdmin.  
  Status: ✅ cherry-picked with manual conflict resolution. Import conflict in `django/db/models/query.py` resolved by keeping the multi-line import (`RemovedInDjango70Warning`, `RemovedInDjango71Warning`, `warn_about_external_use`). `select_related()` change applied cleanly.

## Summary

- **Cherry-picked:** 45 of 46 commits
- **Adapted and applied:** 1 commit (`ca5746b868` — `QuerySet.aiterator()` `chunk_size=None` deprecation), manually ported to the native async API
- **Manual conflict resolution:** 1 commit (`99672c672a` — import line in `django/db/models/query.py`)
- **Result:** `native-async-orm` branch is now fully in sync with the 46 upstream commits from `django/django:main`.

## Next steps

1. Run the full test suite to ensure nothing is broken by the sync.
2. Push the updated `native-async-orm` branch to GitHub (if not already pushed).
