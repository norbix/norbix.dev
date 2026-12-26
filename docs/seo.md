# Technical SEO audit · norbix.dev

26 December 2026 · Local production builds and read-only HTTP checks · No deployment

## Summary

Hugo 0.145.0 and PaperMod publish a personal engineering blog through GitHub Pages. The existing homepage title, WebSite and Person already identified Norbert Jakubczak as Norbix. The site now has 225 public pages with distinct self-canonicals, one AboutPage and 41 BlogPosting records. The Person works for https://shn.norbix.dev/#organization.

## Baseline, causes and fixes

| Finding | Cause and implementation | Verified result |
| --- | --- | --- |
| Six archive pages canonicalized to page one | The list permalink ignored pagination. Compute URLs from the same collection PaperMod paginates. | Six self-canonicals with page numbers in titles and descriptions |
| 178 uses of the generic description, including the error page | Taxonomies used site defaults. Generate descriptions from archive type, term and actual posts. Centralize HTML and social values in the site SEO partial. | Unique titles and descriptions across 225 public pages |
| Five nonexistent icon paths on each of 226 pages and only one page with an OG image | Theme defaults assumed absent files. Generate icons from the avatar and use it as the social fallback. Retain multiple page images. | All public pages have local icon, OG and Twitter images |
| Broken work CTA, missing generic-protocol.jpg and unformatted example paths | The heading slug changed and the article already contained its real banner. Correct the fragment, remove the broken duplicate, and format API examples as code. | Zero missing local targets or fragments. No artificial routes |
| About counted as a blog post, 404 marked indexable | The previous template treated all regular pages as articles and used the production robots default. | AboutPage, 41 posts linked to Blog and Person, explicit noindex on the error page |
| Eight articles had multiple H1s and layouts nested main landmarks | Article headings duplicated the template H1. Use a site render hook and keep one main wrapper. | One H1 and one main per public page |
| 58 image references lacked width | Reserve image geometry and keep CSS height automatic. Resize large Markdown images and the homepage avatar with Hugo. Load Mermaid and Lightbox only on relevant pages. | All 58 remaining image references have dimensions. Sum of referenced image file sizes fell from 43.25 to 28.55 MB across the site, counting occurrences, excluding the broken file. This is not a single page transfer measurement. |
| Two Google style guide paths and the unused LinkedIn badge script returned 404 | Link the guides to verified revisions in Google's repository and remove the unused script. | Both replacement URLs returned 200. Personal LinkedIn links remain. |

Hugo still generates 219 sitemap URLs with lastmod from content metadata. The six pagination URLs are reachable through archive links. All 174 existing HTML redirects still point directly to public targets. The sitemap omits them and the error page. The direct live /404.html file returned 200 before deployment, so the new noindex is important.

## Modified files

- Deployment and validation — `.github/workflows/deploy.yml`, `scripts/check_seo.py`, `.gitignore`
- Settings and styling — `hugo.toml`, `assets/css/extended/branding.css`
- Layouts — `layouts/index.html`, `layouts/_default/{baseof,single,terms}.html`, `layouts/_default/_markup/{render-heading,render-image}.html`
- Partials — `layouts/partials/{head,extend_head,seo}.html`, `layouts/partials/templates/schema_json.html`
- Content — `content/about.md` and the index.md files under content/posts for api-styles-and-contracts, architectural-patterns, design-patterns, generic-protocol-pattern-in-go, google-style-guides, integration-patterns, saas-microservices and vanilla
- Documentation — README.md and docs/seo.md

No upstream theme changes. Recheck the list pagination collection and image helper when updating PaperMod.

## Reproduction and CI

Use Hugo 0.145.0 with the pinned PaperMod submodule and Python 3.10+ from the repository root. Start with a fresh destination so stale files cannot conceal broken links.

```sh
out=$(mktemp -d)
hugo --minify --destination "$out"
python3 scripts/check_seo.py "$out" --external "$out-external.txt"
```

The main push workflow runs the validator before publishing to gh-pages. The default input is public/. The gate parses generated HTML, CSS references, XML, robots rules and JSON-LD using the Python standard library. It rejects missing local files, fragments, redirect chains, invalid sitemap membership, conflicting canonicals, unexpected indexability, missing metadata, identity regressions and duplicate titles or descriptions. Review legitimate exceptions explicitly when adding new page types. It does not execute JavaScript or inspect third-party resources.

For an optional external report, review the exported URLs and run this separately from CI. Use read-only GET requests and follow redirects. Check failed destinations manually before editing a reference.

```sh
while IFS= read -r url; do
  curl -sS -L --proto '=https,http' --max-redirs 5 --max-time 12 \
    -o /dev/null -w '%{http_code} %{num_redirects} %{url_effective}\n' -- "$url"
done < "$out-external.txt"
```

## Results and limitations

- Production and warning-strict builds passed locally. The validator passed 225 public pages, 174 aliases and 92 JSON-LD blocks. HTML routes, robots.txt and sitemap.xml were preserved. No public page had a missing or conflicting canonical. Each public page's URL returned HTTP 200 directly on the existing live site. Live robots.txt and sitemap.xml returned 200.
- Temporary negative tests rejected duplicate titles, omitted canonical, unexpected noindex, broken link, missing script, malformed JSON-LD, absent description, invalid sitemap URL and blocked robots rules, plus a self-redirect.
- Of 73 distinct outbound destinations, GoPlay and LeetCode returned 403 and personal LinkedIn returned 999. The remaining destinations returned 200 directly or after redirects. Automated refusal does not establish a dead link. No forms were submitted.
- Single mobile Lighthouse 9.6.8 runs in headless Edge against local homepages. SEO 100 → 100, performance 96 → 98, LCP 2.71 → 1.36 s, CLS 0 → 0, total blocking time 0 → 159 ms. Repeat the blocking-time measurement before attributing the difference to a change. These are lab samples, not field Core Web Vitals. INP was not measured. Remote CI, Google-selected canonicals and indexing remain unverified.

## After an authorized deployment

1. Open the correct Search Console property for https://norbix.dev/. Fetch robots.txt and sitemap.xml, verify HTTPS and submit or refresh the sitemap.
2. Use URL Inspection and Test Live URL on the homepage, About, a post, /posts/page/2/ and /tags/go/page/2/. Compare rendered metadata, crawl access, response status and declared canonical. After recrawl compare Google's selected canonical. Check an unknown path returns 404.
3. Validate Person, Blog and an article with breadcrumbs in Schema.org Validator and eligible types in Rich Results Test. Confirm the organization ID is https://shn.norbix.dev/#organization in Person.worksFor.
4. Export current Page indexing examples. Reconcile the historical 7 missing, 70 non-indexed, 3 redirected and 1 canonical-conflict observations by URL and reason. Keep legitimate redirects and intentional exclusions. Fix actual broken sources before requesting validation or indexing of changed pages.
5. Review mobile Core Web Vitals, including field INP where enough data exists. Compare branded clicks, impressions and positions for NORBIX, SHN, Software House NORBIX and Norbert Jakubczak over comparable periods. No ranking or indexing outcome is assumed.
