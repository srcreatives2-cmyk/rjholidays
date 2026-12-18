# How to publish a blog post on rjholidays.online

You never edit HTML. You add ONE text file; GitHub builds the page, updates the blog listing and the sitemap, and publishes it.

## Steps (works from a phone or laptop)
1. **Photo first (optional but recommended):** on GitHub open the `images/blog` folder → *Add file → Upload files* → upload a WebP/JPG about 1200×630 px (keep the file small, under ~200 KB). Name it with lowercase letters and dashes, e.g. `kashmir-in-december.webp`.
2. Open the `posts` folder → *Add file → Create new file*.
3. Name it like the web address you want, ending in `.md`, e.g. `kashmir-in-december.md`
   (it will be published at `rjholidays.online/blog/kashmir-in-december.html`).
4. Open `_TEMPLATE.md`, copy everything, paste it into your new file and replace the text.
5. Click **Commit changes**. Wait about 2 minutes. The post is live.

## The top block (between the two `---` lines)
| Field | Required | Notes |
|---|---|---|
| `title` | yes | Shown as the page title and headline |
| `date` | yes | `2026-12-20`. **A future date = scheduled**: the post goes live on that day (the site rebuilds every night) |
| `category` | yes | Must match exactly: Destination Guides, Trekking, Road Trips, Adventure Tours, Travel Tips, Itineraries, Family Tours, Weekend Getaways, Honeymoon Packages, Packing Guides |
| `summary` | yes | 1–2 sentences for the blog card and Google |
| `tags` | no | Comma separated |
| `image` | no | File name from `images/blog/` (or a full https link) |
| `author` | no | Default: Rahul Labroo |
| `package` | no | kashmir, himachal, ladakh, uttarakhand, sikkim or nepal – picks the package shown in the sidebar (guessed from the title if left out) |
| `snapshot` | no | `Best Time=Oct–Mar \| Duration=5–7 Days \| Budget=₹18,500 onward` (a small facts box) |
| `updated` | no | Date you last improved the post |
| `draft` | no | `draft: true` keeps it unpublished |

## Writing format
`## Heading`, `### Sub-heading`, `- bullets`, `1. numbered`, `**bold**`, `*italic*`, `[text](link)`, `> **Tip:** …`, tables with `|`, photos with `![description](images/blog/file.webp "caption")`.
A section titled `## Frequently Asked Questions` with `###` questions becomes an FAQ.

## Unpublish / change / delete
- Change: edit the `.md` file and commit.
- Unpublish: add `draft: true` or delete the file – the page is removed automatically.

## If something goes wrong
GitHub → the **Actions** tab → "Build blog" shows a red ✗ and a plain message (for example "missing field: summary"). Fix the file and commit again; the other posts are not affected.

## Quality tips
Aim for 600+ original words, real details from your own trips, one clear topic per post, and a link to the matching package. 2–3 strong posts a week usually beat daily thin ones.
