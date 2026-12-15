# SEO change log

Every SEO change, newest first, with the numbers before it so it can be judged (and undone) later.
Google needs about 4 to 8 weeks to settle after a change, so don't change the same page again before that.

| Date | Page | Change | Before (28 days) | Why |
|---|---|---|---|---|
| 2026-12-15 | /blog/event-poster-flyer-design-tips and /blog/gala-booklet-to-led-signage | One sentence added to each, linking to /blog/report-design-people-read (event post: "how to turn a dense report into something people read"; gala post: "report design tips"). `updated` dates not bumped | /blog/report-design-people-read: avg 17.0, 79 impressions, 1 click; event post 7.1 (128, 0 clicks); gala post not in the report's page list | The report design post had only 2 internal links (blog index and topic page), under our minimum of 3; now 4 |
| 2026-12-04 | /blog/page/2 (and later pages) | Own title "Branding & Marketing Tips, Page N \| DYAD Blog" (was the /blog/ title plus " (Page N)", 62 characters) and own meta description (was a copy of /blog/'s), set in `build_index()` in `_tools/blog.py` | n/a (page new on 2026-12-04, when the 25th post went live) | seo_check flagged the long title and duplicate description |
| 2026-12-03 | all pages (schema, footer), /privacy, /terms, /llms.txt | Added legal name "Dyad Marketects, LLC": `legalName` in the Organization schema, footer copyright, Privacy and Terms (operator, contact block, effective date), llms.txt and FACTS.md. Brand name and titles unchanged | n/a (no ranking change expected) | Vince filed the LLC; legal pages and schema should name the legal entity |
| 2026-11-23 | / and /about | Founder bio names "also known as DYAD Grow, DYAD NM and DYAD Marketing" | dyad marketing 7.4 (30 impressions), dyad 5.3 (18), dyad nm not seen | Vince saw dyadgrow.com missing from the regular results for "dyad nm" |
| 2026-11-18 | /web-design | Title "Web Design & Development in Albuquerque \| DYAD Marketects" -> "Web Design Company in Albuquerque, NM \| DYAD Marketects" | page avg 76.6, 325 impressions, 3 clicks; "web design albuquerque" ~90 | match "web design company albuquerque" searches |
| 2026-11-18 | /social-media-marketing | Title -> "Social Media Marketing Agency, Albuquerque \| DYAD Marketects" | page avg 76.8, 177 impressions, 0 clicks | match "social media marketing agency albuquerque" |
| 2026-11-18 | /video-photo-production | Title -> "Video Production Company in Albuquerque, NM \| DYAD"; VideoObject schema for the RREC video board videos | page avg 62.7, 51 impressions, 0 clicks | match "video production company" searches; video results |
| 2026-11-18 | /branding-logo-design | Title -> "Logo Design & Branding in Albuquerque, NM \| DYAD Marketects" | page avg 42.9, 30 impressions, 1 click | lead with "logo design albuquerque" |
| 2026-11-18 | / | VideoObject schema for the brand reel (no visible change) | page avg 6.5, 105 impressions, 10 clicks | video results |
| 2026-11-18 | /llms.txt | Lists all 7 case studies (was 2) | n/a | AI assistants |
