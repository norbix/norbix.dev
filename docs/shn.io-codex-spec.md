# Build the Software House NORBIX website

## Objective

Create a commercial website for Software House NORBIX at `https://shn.norbix.dev/`. Present it as a software house that designs, builds, and operates production systems. Help prospective customers understand the services, see examples of the engineering work, and start a project conversation.

## Repositories

- Reference implementation: `C:\Users\norbe\Desktop\priv\codebases\norbix.dev`. Read its `AGENTS.md`, `hugo.toml`, `layouts/index.html`, `layouts/_default/baseof.html`, homepage CSS under `assets/css/extended/`, and `.github/workflows/deploy.yml`. Follow its Hugo conventions for configuration, Markdown content, site-level templates, and assets. Use the blog’s restrained typography and clear navigation as design references. Treat the reference repository as read-only.
- New project: `C:\Users\norbe\Desktop\priv\codebases\shn.io`. Initialize it as a standalone Hugo Git repository for a dedicated GitHub repository named `shn.io`. Check for an existing directory or repository and preserve any existing work. Request workspace access if the sibling path is outside the writable roots.
- Build with custom Hugo layouts and CSS. Keep the company site independent of PaperMod. Use the blog’s deployment workflow as a reference for the Hugo build. Choose production deployment settings once a commercial hosting target is known.

## Site structure

| Page | Content |
| --- | --- |
| Home | Display **Software House NORBIX** and lead with **Full-stack software engineering for production systems**. Introduce the services, feature selected work, and link **Discuss a project** to Contact. |
| Services | Describe the deliverables below in terms a prospective customer can assess. |
| Selected Work | Publish anonymized case studies with a shared layout. Cover the challenge, Norbert’s contribution, and any verified outcome. |
| About | Introduce Norbert Jakubczak as the engineer behind Software House NORBIX. Include an **Engineering blog** link to **https://norbix.dev/**. |
| Contact | Show the approved business email and address. Use a direct email link once the address is confirmed. |

Use **Services · Selected Work · About · Contact** in the main navigation and repeat the **Engineering blog** link in the footer.

### Services

- **Backend and distributed systems** — design and build APIs, event-driven services, and integrations in Go, Python, and TypeScript.
- **Cloud and developer platforms** — build AWS and Kubernetes infrastructure, automate delivery, and enable developer self-service.
- **Production reliability** — improve observability, support production incidents, and address performance, scalability, and cloud costs.

### Selected work

Use these examples from Norbert’s engineering experience as the starting material:

- Distributed backend services for SaaS workloads, including APIs, asynchronous messaging, and production support.
- Go and Python services for an internal developer platform, enabling self-service workflows in AWS and Kubernetes.
- Deployment pipelines and infrastructure automation for production financial systems.

Keep employer and client names anonymous. Attribute prior work to Norbert’s engineering experience. Use qualitative outcomes supported by the profile and omit unverified metrics, testimonials, or claims that prior employers were company clients. Keep any unconfirmed contact fields in configuration as empty values and document how to supply them before launch.

## Hugo implementation

- Set `baseURL` to `https://shn.norbix.dev/` and the title to `Software House NORBIX`.
- Use a shared base template for the header, navigation, and footer. Add layouts for the homepage, standard pages, and the work listing and case studies.
- Keep editable copy in Markdown. Place services in `content/services/` and case studies in `content/work/`. Use front matter to select featured projects for the homepage. Keep the blog URL and contact details in site configuration.
- Use a light background, readable typography, and one accent color. Give project descriptions prominent space and use responsive layouts, visible keyboard focus, and semantic headings.
- Add a README with local preview and build commands, instructions for editing content and contact details, and the production hosting decision still needed. Publishing and DNS changes require separate authorization.

## Acceptance criteria

- `hugo --panicOnWarning` succeeds from the new repository root.
- The homepage, Services, Selected Work, individual case studies, About, and Contact render. Navigation and the project inquiry link reach their intended destinations.
- The Engineering blog links on About and in the footer point to `https://norbix.dev/`.
- Verify the homepage and one case study at desktop and mobile widths. Check keyboard navigation and visible focus.
- Before launch, confirm the publishable contact details and review the case studies for accuracy and anonymity.
