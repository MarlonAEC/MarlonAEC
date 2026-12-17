# Hi 👋 I'm Marlon A. Espinosa Castaneiras

### Senior Mobile Engineer · iOS and Android · AI-agent development · Toronto, Canada

I build mobile apps, and these days I build them with a team of AI agents: several coding agents working in parallel, each from a written brief on its own branch, held to the same checks a senior engineer would apply, with a person approving every release. This is the story of how I got here.

---

## 1. Cuba: learning to think under pressure (2013 – 2018)

I studied Computer Science at Universidad de Oriente in Cuba. The part of university that shaped me most was competitive programming: my team reached the **ACM-ICPC Caribbean Finals three times** (2014, 2015 and 2017, best finish 13th), and in 2017 we won **1st place in the Caribbean ICPC AI tournament**, writing programs that played Connect 4 against other teams' programs.

ICPC taught me the habits I still use every day: read the whole problem before writing code, find the approach with a ceiling high enough to win, and know the difference between "it works on my examples" and "it's correct".

## 2. Barcelona: my first product work (2021)

As a freelance React developer in Barcelona, I built the interface of a backup-management console for Ancert, Spain's national notary certification agency. It was my first time turning a command-line tool into something non-engineers could use safely, and it showed me how much of software quality is decided in the interface.

## 3. Garage and Dynamite: retail mobile at scale (2021 – 2026)

I spent more than four years at Groupe Dynamite, the Canadian fashion retailer behind Garage and Dynamite (300+ stores). I became the technical decision-maker for both brands' React Native apps, with final review rights over code in every company repository, and shared leadership of the mobile team with our engineering manager. The Garage iOS app is rated **4.9/5 from 34K ratings**.

There I designed one app codebase serving two brands in the US and Canada, led the move from JavaScript to TypeScript, integrated native iOS and Android SDKs for sign-in, crash reporting, customer chat and marketing, automated our releases, and moved our content system to Google Cloud. I mentored engineers and ran our lunch-and-learns.

Retail taught me that a release is a business event: you plan around sales, you ship behind flags, and you never surprise the people running the stores.

## 4. Commit: my first AI product (2023 – 2025)

In parallel, as a contractor, I led an AI job-matching app at Commit from nothing to launch in **under five months**: the React Native app, a GraphQL backend connecting it to Gemini and OpenAI, and an AI training chat built on the OpenAI Assistant API. The launch helped the startup raise its next funding round. It was my first time putting language models in front of real users, and it changed what I thought one small team could build.

## 5. Mejuri: one engineer, run like a team (2026 – present)

At [Mejuri](https://apps.apple.com/us/app/mejuri/id6456223179) I'm the sole engineer on the iOS app (React Native, Expo). Mejuri's web store runs on Shopify Hydrogen, and the app has to agree with it on every price, stock state and promotion.

Being one engineer pushed me to build an **AI engineering setup that lets one person run the app like a team**: agents do the routine work, people supervise and decide, and every change passes the same checks.
- A **review gate** that combines scripted checks with AI reviewer agents; anything serious is blocked until a person signs off with a reason. It is now a required check on every change for both the website and the app, and each issue it misses becomes a new rule. A custom reviewer agent cut its AI cost by about 45% while still catching every real bug in its test set.
- **Fleets of parallel agents** that take a ticket to a reviewed, tested change, verified on throwaway simulators that refuse to touch production. That is how test coverage went from **29% to 97%** while features kept shipping.
- An approved design for **self-running maintenance**: monitoring agents turn errors into ranked tickets and a bot builds verified fixes for the simple ones, with limited identities, an off switch, a daily cap and nothing merged without a person.
- A tool that lets anyone tap a component on the phone and send feedback straight to an AI agent, pointing at the exact line of code. I also taught our designers to create app animations in Figma with Claude.

Along the way I made product pages open **64% faster**, moved the app and website onto **one shared package of business rules** (fixing 10 live bugs where the app told customers something different from the website), and, on our visual search project, showed with data that the existing approach could never pass 60% and redirected it to training a custom model: the right product now appears in the top 5 results for **84% of phone photos, up from 6%, in 8 days**.

## 6. MAAI Software: building products with agents (2025 – present)

In November 2025 I founded [MAAI Software Inc.](https://maaisoftwareinc.ca), a consultancy that designs and builds mobile and web platforms for clients, delivered by one architect directing a team of AI agents. A coordinating agent splits the plan into self-contained briefs, coding agents build in parallel on separate branches, review and security agents check the work, and agents can merge only when every check passes. Only a person releases to production. Every product we ship can also be run by an AI assistant through its own MCP server, with the same permissions as its app and a person confirming anything that changes data or money.

- ⚽ **[FutCast](https://futcast.com)**: live football results, official highlights, league tables and podcasts, open without an account. I chose, in writing, fully native **SwiftUI and Jetpack Compose** apps on a shared **Kotlin Multiplatform** core, and designed how its coroutines and Flows reach SwiftUI safely under Swift 6. In November I led its pivot away from AI-narrated audio recaps, which needed paid AI calls and a human review for every episode, to what fans actually open the app for; paid AI generation dropped to zero. Every version ships only when both apps have every feature, and both stores go live at the same moment. Live on the [App Store](https://apps.apple.com/app/id6830873962), [Google Play](https://play.google.com/store/apps/details?id=com.futcast.app) and the web.
- 🧹 **[Operali](https://operali.com)**: clock-in and payroll app for a cleaning company with 14 locations. I found security gaps in the client's old app and designed the rebuild: passwordless sign-in, encrypted sessions in the phone's secure storage, NFC check-ins that can't be faked or replayed, clock-ins that work offline and sync later, payroll to the cent that replaced spreadsheets, and signed over-the-air updates from our own update server. Live on the [App Store](https://apps.apple.com/ca/app/operali/id6830006192), [Google Play](https://play.google.com/store/apps/details?id=com.operali.app) and the web.

In October 2026 I also joined Google's **Agents for Impact** hackathon in Toronto, where I organized our team into five parallel workstreams and owned the architecture and deployment of an [AI agent that routes surplus food to food banks](https://github.com/MarlonAEC/A4I2026-challenge-2-food-equity) (Gemini, ADK, Cloud Run).

## 7. How I work

- **Write the decision down.** Every major choice gets a short written record, so the next person (or agent) knows why.
- **Measure before arguing.** I add measurement first, then change things; the numbers above all started with a baseline.
- **Kill capped approaches early.** If the best possible result of a path is not good enough, change paths.
- **Agents do the work, people own the outcome.** Clear briefs, strict checks, limited permissions, and a person approving every release.
- **Results, not activity.** I care about faster screens, fewer bugs and safer releases, not how many pull requests it took.

## 8. What's next

I want to do this at a larger scale: native iOS and Android apps used by millions of people, built by engineers who know how to direct AI agents well, and to help teach a whole team to work that way.

Outside work, I fold origami. It's the same pleasure as good software: simple rules, careful steps, and something surprising at the end.

- 🖥️ Portfolio: [mae-c.space](https://mae-c.space)
- 📦 Open source: [data-structures-typescript](https://github.com/MarlonAEC/data-structures-typescript) on [npm](https://www.npmjs.com/package/data-structures-typescript)
- ✉️ [marlon9402@outlook.com](mailto:marlon9402@outlook.com)

### Tech

<p align="left">
  <img src="https://skillicons.dev/icons?i=swift,kotlin,react,ts,nodejs,nextjs,graphql,supabase,postgres,gcp,docker,githubactions,python,pytorch,figma&perline=15" alt="Swift, Kotlin, React Native, TypeScript, Node.js, Next.js, GraphQL, Supabase, PostgreSQL, Google Cloud, Docker, GitHub Actions, Python, PyTorch, Figma" />
</p>

Plus Expo, SwiftUI, Jetpack Compose, Kotlin Multiplatform, Claude Code, MCP, Sentry and Fastlane.

### Socials

<p align="left"> <a href="https://www.linkedin.com/in/marlonaec" target="_blank" rel="noreferrer"><img src="https://raw.githubusercontent.com/danielcranney/readme-generator/main/public/icons/socials/linkedin.svg" width="32" height="32" alt="LinkedIn" /></a> <a href="https://www.github.com/MarlonAEC" target="_blank" rel="noreferrer"><img src="https://raw.githubusercontent.com/danielcranney/readme-generator/main/public/icons/socials/github.svg" width="32" height="32" alt="GitHub" /></a> <a href="http://www.instagram.com/marlon_coder" target="_blank" rel="noreferrer"><img src="https://raw.githubusercontent.com/danielcranney/readme-generator/main/public/icons/socials/instagram.svg" width="32" height="32" alt="Instagram" /></a> <a href="https://www.stackoverflow.com/users/6673107/marlon-alejandro-espinosa-cast" target="_blank" rel="noreferrer"><img src="https://raw.githubusercontent.com/danielcranney/readme-generator/main/public/icons/socials/stackoverflow.svg" width="32" height="32" alt="Stack Overflow" /></a></p>

### GitHub stats

<a href="https://github.com/MarlonAEC"><img src="https://github-readme-stats.vercel.app/api?username=MarlonAEC&show_icons=true&count_private=true&title_color=0891b2&text_color=ffffff&icon_color=0891b2&bg_color=1c1917&hide_border=true" alt="MarlonAEC's GitHub stats" /></a>
<a href="https://github.com/MarlonAEC"><img src="https://github-readme-stats.vercel.app/api/top-langs/?username=MarlonAEC&langs_count=8&layout=compact&title_color=0891b2&text_color=ffffff&bg_color=1c1917&hide_border=true" alt="Top languages" /></a>

<a href="https://github.com/MarlonAEC"><img src="https://github-readme-streak-stats.herokuapp.com/?user=MarlonAEC&stroke=ffffff&background=1c1917&ring=0891b2&fire=0891b2&currStreakNum=ffffff&currStreakLabel=0891b2&sideNums=ffffff&sideLabels=ffffff&dates=ffffff&hide_border=true" alt="GitHub streak" /></a>

### Support me

<a href="https://www.buymeacoffee.com/marloncoder"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" width="200" alt="Buy me a coffee" /></a>
