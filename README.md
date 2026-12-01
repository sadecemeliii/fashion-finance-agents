# Fashion & Finance Agents

**English** · [Türkçe](README.tr.md)

A small "company" of [Claude Code](https://claude.com/claude-code) agents that runs a personal wardrobe and a personal budget.
Nine agents work on two floors under a manager, meet at two tables, and share plain Markdown files as their memory.

**▶ Live demo:** [sadecemeliii.github.io/fashion-finance-agents](https://sadecemeliii.github.io/fashion-finance-agents/) opens the app with sample data. Nothing you type there leaves your browser.

> **Status: work in progress.** This project is still under active development. Agents, file formats and the app may change, and some features are incomplete.

## How it is organised

```
                    manager
          ┌────────────┴────────────┐
   Finance floor                Fashion floor
   accountant                   inventory-keeper
   payment-tracker              style-advisor
   budget-bridge  ◄──────────►  outfit-builder
                                shopping-advisor
                                deal-hunter
```

| Agent | Job |
|---|---|
| `manager` | Routes each request to the right agent or floor and sums up the result. |
| `inventory-keeper` | Turns clothing photos into an inventory table. |
| `style-advisor` | Writes lasting style rules (colour, cut, pairing). No trend chasing. |
| `outfit-builder` | Builds colour-matched outfits from what you own. |
| `shopping-advisor` | Finds wardrobe gaps and the pieces that unlock the most outfits. |
| `deal-hunter` | Searches discounts for a requested item. |
| `accountant` | Keeps income, costs and debts; calculates what is left over. |
| `payment-tracker` | Tracks due dates and lists upcoming payments. |
| `budget-bridge` | Connects the floors: "Can I afford this jacket? Now or later? How much to save per month?" |

Two slash commands hold meetings: `/fashion-table <topic>` and `/finance-table <topic>` call every agent on that floor in parallel, collect at most two sentences from each, and end with the manager's decision.

Agents reply in the language you write in. In Turkish every agent, floor and table uses its Turkish name (for example `accountant` becomes **Muhasebeci** and `outfit-builder` becomes **Kombinci**), and you can call agents by those names too; the ids in commands stay English. The full list is in [CLAUDE.md](CLAUDE.md) and in the [Turkish README](README.tr.md).

## What you can track
**Credit cards and debts.** Tell the `accountant` about your cards (limit, current balance, statement and due days), loans and any other debts, and it records them in `finance/budget.md`. It then works out your monthly payments and how much money is left over. The `payment-tracker` keeps every due date in `finance/payments.md` and lists the upcoming ones when you ask. With the agents you can add as many cards and debts as you need.

**In the app** you can also add as many credit cards, loans and other debts as you need, whenever you like, from **Plan → Cards & debts**:
- **Credit card:** name, limit and the amount owed now. The overview shows each card's balance, available limit and the day its limit gets tightest. Spending on a card and payments to it update the balance.
- **Loan or other debt:** name, monthly payment, payment day, payments left and the account it is paid from. The payments are added to the plan, and the overview shows how many are left and the total still to pay.

Removing a card or debt also removes its scheduled payments. The cash-flow forecast adds a column for every card and includes all instalments and payoffs month by month. With Claude, the Assistant can add or remove cards and debts too.

<p align="center"><img src="docs/app-debts.png" alt="Cards & debts: list of cards and loans with forms to add more" width="320"></p>

**Clothes.** Owned items, a wishlist with prices, outfits, a colour guide and size charts. The `budget-bridge` checks a clothing link against your budget and debts before you buy.

**Photos of your clothes.** In the app you can add a photo to every piece in your wardrobe and every wishlist item, either when you add it or later with **Add photo** / **Change photo**. On a phone you can take the picture with the camera or pick one from the gallery. Photos are shrunk to 640 px so they use little space. With the agents, just drag a photo into the Claude Code chat and say which item it is; the `inventory-keeper` saves it into `wardrobe/photos/` and records the item (type, colour, fabric). You can also drop photos into that folder yourself.

## Design choices
- **Costs nothing when idle.** No scheduled tasks, triggers, monitors or price alerts. `.claude/settings.json` denies the scheduling tools, and every agent is told to work only when asked.
- **Short answers.** Agents answer in at most 3–4 sentences, stay silent on topics outside their job, and ask one question instead of guessing.
- **Plain files as memory.** Everything lives in `wardrobe/` and `finance/` as Markdown or JSON, easy to read and to diff.
- **Personal data stays out of git.** `.gitignore` excludes photos; the files in this repo contain made-up example data only.

## Quick start
```bash
git clone https://github.com/sadecemeliii/fashion-finance-agents
cd fashion-finance-agents
claude                          # talk to all agents, e.g. "@outfit-builder what can I wear today?"
claude --agent manager          # or open one agent directly
```
The first time you open the repository in Claude Code, Claude asks whether you want to use the app as an artifact in Claude. Say yes to have it published for you (your data is then saved in Claude and the Assistant tab works), or no to keep using it in the browser; it only asks once.

Then replace the example data by simply talking to Claude Code (see the next section).

### Do everything by chatting
You never have to open folders or edit files by hand. Write what you want in Claude Code and the agents copy the files, edit `wardrobe/` and `finance/`, and run the tools themselves. For example:

- **Add a clothing photo:** drag the photo into the Claude Code chat and write *"This is my black denim jacket, size M."* The `inventory-keeper` saves the photo into `wardrobe/photos/` and adds the jacket to your inventory with its type, colour and fabric.
- **Edit your sizes:** write *"Store X, T-shirt, size M: length 70, chest 54, sleeve 22"* or paste a size chart. The `inventory-keeper` updates `wardrobe/sizes.json` and redraws the size-chart images (the tool needs Pillow).
- **Your own categories:** *"Put my vet bills under a new 'Pets' category."* The agents use whatever categories you like in `finance/`.
- **Change anything:** *"The jeans are actually size 32"*, *"Remove the grey hoodie"*, *"Move the coat from my wishlist to my wardrobe."*
- **Money:** *"My salary is 30,000 on the 15th, rent is 10,000 on the 1st"*, *"Add my credit card: limit 20,000, I owe 6,000"*, *"What do I have left this month?"* The `accountant` and `payment-tracker` keep `finance/` up to date.
- **Both floors:** paste a product link and ask *"Can I afford this?"*; the `budget-bridge` checks it against your budget and debts.

You can write in English or Turkish. These files are the agents' memory in the repository; the app keeps its own data in your browser (or in Claude if you use it as an artifact).

Optional skills are listed in [SKILLS.md](SKILLS.md).

## The app
`app.html` is a single-file budget + wardrobe app that anyone can use. There is nothing to install and no account:

1. Open the [live demo](https://sadecemeliii.github.io/fashion-finance-agents/), or download [`app.html`](app.html) and open it in any browser (phone or computer). The demo keeps its sample data in your browser; to start with your own data, use **Settings → Delete all data**.
2. Pick your language and currency, and enter the cash you have now.
3. Under **Plan**, add your income and regular bills, your credit cards, your loans and other debts, and any one-off payments.
4. Record spending and income with **+ Add** as it happens.

**Nothing changes on its own.** Your cash only moves when you record something. Bills and instalments appear under *Upcoming*, and you tap **Paid** or **Received** when they really happen. Daily food and commute estimates are optional, are off by default, and only affect the forecast.

**You control everything.** Every income, bill, card, loan, debt, clothing item, wishlist entry and clothing photo can be added or removed in the app. In **Settings** you can change the language and the currency, add your own spending and income categories (for example *Pets*, *Gifts* or *Scholarship*) or remove the ones you do not use, correct your cash on hand, set daily estimates, and delete all data.

**Your own categories.** The app starts with common categories (food, transport, clothing, subscriptions, fun, debt payments, other; salary, side income, other income). Under **Settings → Categories** you can add any category you like and remove the ones you do not need; they appear in the entry form and get their own colour in the spending chart. Past entries keep their category, and **Reset to default categories** brings the original list back. *Debt payment* always stays, because card and debt balances depend on it.

**English and Turkish.** The app is available in English and Turkish (Türkçe). It opens in Turkish when the phone or browser is set to Turkish, and you can switch at any time on the first screen or in **Settings → Language**. Dates, month names and number formats follow the language (for example `1,250.50` in English and `1.250,50` in Turkish). Your data stays the same when you switch.

<p align="center"><img src="docs/app-overview-tr.png" alt="The overview screen in Turkish" width="260"></p>

**Your data stays with you.** Data is saved only in your browser on that device. Use **Settings → Download backup** to keep a copy or move to another device, and **Restore backup** to load it. **Load sample data** fills the app with made-up numbers if you just want to look around. Browsers usually give a page about 5 MB of storage; that is room for roughly 50–100 clothing photos next to your budget data, and the app warns you if it ever fills up.

It shows cash on hand, each card's balance and available limit, what is left on each loan or debt, upcoming payments, a month-by-month cash-flow forecast, a spending chart by category, your wardrobe, a wishlist with prices, a colour-matching guide and size charts.

| First start | Overview | Plan |
|---|---|---|
| <img src="docs/app-setup.png" alt="First start: choose currency and enter cash on hand" width="260"> | <img src="docs/app-overview.png" alt="Overview: cash, cards, loans, upcoming payments" width="260"> | <img src="docs/app-plan.png" alt="Plan: cards and debts, money left over by month, cash flow" width="260"> |

| Wardrobe | Colour guide | Settings |
|---|---|---|
| <img src="docs/app-wardrobe.png" alt="Wardrobe: owned items" width="260"> | <img src="docs/app-colours.png" alt="Colour guide: which colours pair well" width="260"> | <img src="docs/app-settings.png" alt="Settings: currency, cash, daily estimates, backup" width="260"> |

**With Claude (optional).** When you open this repository with Claude for the first time, Claude asks once whether you want to use the app as an artifact in Claude. Answer yes and it publishes the app for you; answer no and it will not ask again.

**With Claude (optional).** Published as a Claude artifact with the `db`, `user` and `sample` capabilities, the same file keeps its data in the artifact database instead, and two more tabs appear: **Assistant**, a chat with the finance floor that can record expenses and change the plan, and **Charts**, where tables made in chat collect.

## Privacy
- No account, no server, no tracking and no ads.
- The downloaded app makes no network requests. Your numbers and photos never leave your device unless you download a backup and share it yourself.
- Example store links in the sample data point to `example.com` and are not real shops.
- If you publish the app as a Claude artifact, your data is stored in that artifact's database on Claude instead.

## How it is built
- One self-contained HTML file with plain JavaScript and CSS: no framework, no build step, no dependencies, no install.
- Works offline once downloaded, on phones and computers, in light and dark mode, in English and Turkish.
- All visible text goes through one translation table in `app.html`, so adding another language means adding one more table.
- Backups are plain JSON, so your data is easy to read or move.
- The agents are plain Markdown files in `.claude/agents/`; the size-chart tool is a small Python script that needs Pillow.

## Contributing
Issues and pull requests are welcome. Please keep personal data out of commits: use the example files in `wardrobe/` and `finance/`, and never commit real photos, balances or account details.

## Repository layout
```
.claude/agents/      nine agent definitions
.claude/commands/    /fashion-table, /finance-table
.claude/skills/      bundled third-party skills (see SKILLS.md)
wardrobe/            inventory, wishlist, outfits, style rules, colour guide, sizes (example data)
finance/             budget and payments (example data)
tools/size_charts.py draws size-chart images from wardrobe/sizes.json
README.tr.md         this README in Turkish
app.html             budget + wardrobe app (app.html?demo opens it with sample data)
index.html           opens the demo on GitHub Pages
avatars/             agent pictures used by the app
notes.md             shared notebook for the agents
```

## License
MIT for the original files. Bundled skills keep their own licenses; see [SKILLS.md](SKILLS.md).
