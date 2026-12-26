<a href="https://cushlabs.ai/?utm_source=github&utm_medium=profile"><img src="assets/banner.svg" width="100%" alt="Robert Cushman, CushLabs AI Services. An example chat: the assistant answers a question about opening hours from approved facts, then passes a question it can't answer to a person."></a>

I build AI assistants that answer calls and messages for small businesses, in English and Spanish, and I keep them running. Before CushLabs, I led 100+ technology projects as a Senior IT Manager at Praxair (now Linde), a Fortune 300 company with 26,000 employees in 42 countries.

**[🎙️ Talk to my AI voice agent](https://voice.cushlabs.ai/?utm_source=github&utm_medium=profile)** · **[🚀 See the work](#ai-at-work)** · **[🛡️ How I keep AI honest](#how-i-build-ai-you-can-trust)** · **[✉️ Email me](mailto:robert@cushlabs.ai)**

## AI at work

### AI Voice Agent

<a href="https://voice.cushlabs.ai/?utm_source=github&utm_medium=profile"><img src="assets/projects/voice.webp" align="right" width="400" alt="CushLabs Voice home page with a microphone button"></a>

**The problem:** when nobody picks up, the caller tries the next business on the list.

**What it does:** holds a spoken conversation, works out what the caller needs and books appointments.

**How it works:** Claude runs most of the conversations. When a caller wants a time, the agent checks Google Calendar for open slots before it offers one. The transcript and a summary are saved after the call.

**[Talk to Clara](https://voice.cushlabs.ai/?utm_source=github&utm_medium=profile)** · [Code](https://github.com/RCushmaniii/cushlabs-ai-voice-agent)

<br clear="both">

### CushLabs assistant for Facebook Messenger

<a href="https://cushlabs.ai/?utm_source=github&utm_medium=profile"><img src="assets/projects/cushlabs.webp" align="right" width="400" alt="CushLabs home page"></a>

**The problem:** customers ask about prices and hours at 10 p.m., when the owner is at home.

**What it does:** answers in English or Spanish, day and night, and alerts the owner on WhatsApp when a customer asks for a person.

**How it works:** one system serves several businesses and keeps each one's information separate. Simple greetings go to a small, fast model. Real questions go to a stronger one, along with that business's approved information.

**[See it at cushlabs.ai](https://cushlabs.ai/?utm_source=github&utm_medium=profile)** · [Website code](https://github.com/RCushmaniii/cushlabs)

<br clear="both">

### BioJalisco

<a href="https://biojalisco.cushlabs.ai"><img src="assets/projects/biojalisco.webp" align="right" width="400" alt="BioJalisco home page"></a>

**The problem:** an AI looking only at a photo can mistake a Mexican snake for a European one.

**What it does:** identifies wild animals from photos, for a conservation biology team in Jalisco.

**How it works:** before the AI sees the photo, the app looks up which species people have recorded nearby. Afterward it looks the answer up in two scientific databases, GBIF and Mexico's CONABIO. A person approves each record before it appears in the public gallery.

**[Browse the gallery](https://biojalisco.cushlabs.ai/observations)** · [Code](https://github.com/RCushmaniii/biojalisco-species-id)

<br clear="both">

**Also live**

- **[AI Resume Tailor](https://resume.cushlabs.ai)** compares your resume with a job posting and shows what to fix first. [Code](https://github.com/RCushmaniii/ai-resume-tailor)
- **[ExpatDrive](https://getexpatdrive.com)** helps English speakers practice all 103 official questions for the Jalisco driver's license. [Code](https://github.com/RCushmaniii/expat-driver-license-prep)
- **[New York English Teacher](https://www.nyenglishteacher.com/en/)** is the site for my other business, coaching executives in Mexico. [Code](https://github.com/RCushmaniii/ny-eng)

## How I build AI you can trust

AI models make mistakes, and they sound sure of themselves when they do. These are four things I do about it.

<details open>
<summary><b>1. Keep facts out of the AI's hands</b></summary>
<br>

Prices, hours and addresses live in a structured record, not in a pile of documents the AI has to search. The assistant gets them word for word and is told they outrank anything else it finds. When the owner changes a price, the next reply uses it.

</details>

<details>
<summary><b>2. Make "I don't know" a good answer</b></summary>
<br>

If something isn't in the approved information, the assistant is told to say so and offer a person. When a customer sends a photo of an item, it's also told not to promise to check the stock, because it can't, and the customer would be left waiting.

</details>

<details>
<summary><b>3. Try to break it before customers do</b></summary>
<br>

Before a new business goes live, the assistant faces scripted hostile, confusing and off-topic messages in both languages. The test checks what it decided: whether it answered, called a person, or gave away its own instructions. Then someone tries it by hand on the real page.

</details>

<details>
<summary><b>4. Test the path a real message takes</b></summary>
<br>

I learned this one the hard way. Every piece of a change passed its own test, and the customer still got the wrong reply, because the real message took a route the tests never used. Now tests start where a customer's message starts.

</details>

## Where I come from

At Praxair I went from senior developer to Senior IT Manager. The job taught me to care about what happens after launch: who answers when something breaks, and whether the next person can understand the code. I build AI the same way.

**What I work with:** Claude, OpenAI, Vapi, TypeScript, React, Next.js, Astro, Node.js, Python, PostgreSQL, Cloudflare and Vercel.

## Take something useful

- **[AI Idea Validator](https://ai-idea-validator.netlify.app)** asks 23 questions about your business idea, then points out where your answers contradict each other.
- **[Freelance Income Planner](https://freelance-income-planner.vercel.app)** shows what a rate change, a sick week or a tax bill does to your take-home pay.
- **[Operations Decision Tools](https://ai-build-vs-outsource.vercel.app)** helps you decide whether to build a logistics operation or outsource it.
- **[Next.js + Supabase Auth starter](https://github.com/RCushmaniii/nextjs-supabase-auth-starter)** comes with magic-link sign-in and database access rules. MIT licensed.
- **[React + Vite + Tailwind starter](https://github.com/RCushmaniii/react-vite-tailwind-base)** comes with React 19, charts and a working booking demo. MIT licensed.

## After hours

I also make browser games by directing an AI coding agent. There are 18, all free, with nothing to install.

<table>
  <tr>
    <td width="50%" valign="top"><a href="https://games.cushlabs.ai/leap-trail/"><img src="assets/games/leap-trail.webp" width="100%" alt="Leap Trail gameplay: a ghost hunter running across city rooftops"></a><br><b><a href="https://games.cushlabs.ai/leap-trail/">Leap Trail</a></b></td>
    <td width="50%" valign="top"><a href="https://games.cushlabs.ai/nebula-guard/"><img src="assets/games/nebula-guard.webp" width="100%" alt="Nebula Guard gameplay: rows of aliens marching toward a small ship"></a><br><b><a href="https://games.cushlabs.ai/nebula-guard/">Nebula Guard</a></b></td>
  </tr>
</table>

**[Play all 18](https://games.cushlabs.ai)** · [Try today's zombie horde](https://games.cushlabs.ai/barricade/) and get on the daily top 10 · [How the arcade was built](https://games.cushlabs.ai/how-it-was-built/)

## Say hello

Tell me what your customers keep asking, or which calls you miss. I'll tell you honestly whether AI can help.

**[info@cushlabs.ai](mailto:info@cushlabs.ai)** · [cushlabs.ai](https://cushlabs.ai/?utm_source=github&utm_medium=profile) · [LinkedIn](https://www.linkedin.com/in/robert-cushman3/)
