# Draft Google Business Profile posts from norbix.dev

## Goal

Inspect the `norbix.dev` codebase and produce a small, publish-ready series of posts for the Google Business Profile of Software House NORBIX. Ground every post in an actual page, article, service, or demonstrable project in this repository. Draft only; do not publish, schedule, or modify the live website or Google profile.

## Repository review

1. Read `AGENTS.md`, the README, Hugo configuration, content files, relevant data files, and any existing brand or editorial guidance. Follow repository instructions.
2. Inventory the site structure and identify the canonical URLs of relevant published articles and pages. Use the configured base URL and Hugo permalink rules; verify URLs against the built site or a local `hugo` build when practical. Mark draft, future, hidden, or unpublished content as ineligible.
3. Identify NORBIX's stated services, intended clients, technical strengths, tone, languages, and visual identity from the repository. Distinguish company services from the author's personal blog topics. Do not infer a commercial service merely because a technical article exists.
4. Record each candidate's title, source file, URL, publish/update date if available, topic, customer relevance, and any limitations in the evidence.

## Editorial selection

Select 6–8 strong candidates for Google Business Profile **Update** posts. Prioritize content that can help a prospective software engineering client understand a problem, solution, practical lesson, or NORBIX capability. Mix service-oriented and educational topics where supported by the site. Avoid repetitive posts, thin content, generic AI promotion, and articles unrelated to NORBIX's offerings. If fewer than six suitable candidates exist, deliver fewer and explain why.

For each selected post, write original English copy (the site's apparent primary language, unless the repository establishes otherwise) that:

- Opens with a concrete point useful to a potential client; explains one takeaway in approximately 50–100 words.
- Connects that takeaway to NORBIX only when the source supports the connection. Do not invent clients, project outcomes, metrics, testimonials, guarantees, partnerships, or availability.
- Includes a clear call to action to read the full article or learn about the relevant service, with the exact canonical URL for a **Learn more** button. Do not paste a phone number or email address into the post body.
- Uses plain, professional language and avoids hashtags unless there is a clear reason to use one.
- Suggests one suitable image already in the repository (path, subject, and crop/legibility notes), or states that no suitable image exists. Do not assume a blog hero image is suitable without inspecting it; do not generate images.
- Is accurate on its own and does not misrepresent an older article as recent news.

## Deliverables

Create `docs/marketing/google-business-profile/` if necessary and write:

1. `norbix-posts.md`: a short editorial rationale, prioritized posting order, then one complete entry per post with title for internal identification, Google post text ready to paste, button label and exact URL, image suggestion, supporting source file(s), and a one-sentence factual verification note. Include a short list of rejected candidates with reasons.
2. `norbix-posts.csv`: the same selected posts in UTF-8 with columns `priority,title,post_text,button_label,button_url,image_path,source_paths,status`. Quote multiline fields correctly for CSV.

Do not add the drafts as Hugo articles. Do not alter existing content or repository configuration. These files are editorial drafts for review, not authorization to post.

## Quality checks

- Verify that every source path exists, every URL resolves locally to the intended published page where possible, and each factual statement is supported by a cited source file.
- Confirm that the posts are distinct, readable without the linked article, and suitable for the Google Business Profile rather than a long-form blog feed.
- Report any uncertainty about permalink resolution, outdated claims, or images before recommending a draft for publication.
- In the final response, summarize the strongest three posts and give the paths to both deliverables. Do not claim they were published.
