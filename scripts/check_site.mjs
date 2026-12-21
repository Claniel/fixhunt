// Checks the generated web pages in real browsers: Chromium, Firefox and WebKit,
// on a desktop and a phone screen, in the light and the dark theme.
//
//   node scripts/check_site.mjs SITE_DIR [SCREENSHOT_DIR]
//
// It needs the playwright and axe-core packages and the browsers of the
// official Playwright image. Every page must load with no console error, no
// request to another site, working filters and theme switch, and no axe-core
// accessibility violation (colour contrast included).

import { createServer } from "node:http";
import { readFile, mkdir, stat } from "node:fs/promises";
import { createRequire } from "node:module";
import path from "node:path";
import { chromium, firefox, webkit, devices } from "playwright";

const require = createRequire(import.meta.url);
const axeSource = await readFile(require.resolve("axe-core/axe.min.js"), "utf8");
const siteDir = path.resolve(process.argv[2] || "site");
const shots = process.argv[3] ? path.resolve(process.argv[3]) : null;
if (shots) await mkdir(shots, { recursive: true });

const TYPES = {
  ".html": "text/html; charset=utf-8", ".json": "application/json", ".md": "text/markdown; charset=utf-8",
  ".woff2": "font/woff2", ".png": "image/png", ".txt": "text/plain; charset=utf-8", ".xml": "application/xml",
};

const server = createServer(async (req, res) => {
  let file = path.join(siteDir, decodeURIComponent(new URL(req.url, "http://x").pathname));
  if (!file.startsWith(siteDir)) { res.writeHead(403).end(); return; }
  try {
    if ((await stat(file)).isDirectory()) file = path.join(file, "index.html");
    const body = await readFile(file);
    res.writeHead(200, { "content-type": TYPES[path.extname(file)] || "application/octet-stream" }).end(body);
  } catch {
    res.writeHead(404).end("not found");
  }
});
await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
const base = `http://127.0.0.1:${server.address().port}/`;

const pages = [];
for (const sub of ["", "newcomers/", "popular/", "people/", "bounties/"]) {
  try { await stat(path.join(siteDir, sub, "index.html")); pages.push(sub); } catch { /* not built */ }
}

const problems = [];
const fail = (where, what) => { problems.push(`${where}: ${what}`); console.log(`  FAIL ${what}`); };

async function open(browser, options, sub, where) {
  const context = await browser.newContext(options);
  const page = await context.newPage();
  const errors = [];
  // Playwright's WebKit adds a style of its own while it takes a screenshot, which the
  // page's CSP rightly refuses, so messages logged during a screenshot are not counted.
  page.on("console", (m) => { if (m.type() === "error" && !page.shooting) errors.push(m.text()); });
  page.on("pageerror", (e) => errors.push(String(e)));
  page.on("request", (r) => { if (!r.url().startsWith(base) && !r.url().startsWith("data:")) errors.push(`request to ${r.url()}`); });
  await page.goto(base + sub, { waitUntil: "load" });
  await page.waitForTimeout(400);
  return { context, page, errors };
}

async function shot(page, file) {
  page.shooting = true;
  await page.screenshot({ path: file, caret: "initial" });
  await page.waitForTimeout(50);
  page.shooting = false;
}

async function axe(page, where, theme) {
  await page.evaluate(axeSource);
  const result = await page.evaluate(async () => {
    // eslint-disable-next-line no-undef
    const r = await axe.run(document, { runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "best-practice"] } });
    return r.violations.map((v) => `${v.id} (${v.nodes.length}): ${v.nodes.slice(0, 2).map((n) => n.target.join(" ")).join(" | ")}`);
  });
  for (const v of result) fail(where, `axe ${theme}: ${v}`);
}

async function filters(page, where, isBounties) {
  const visible = (sel) => page.$$eval(sel, (els) => els.filter((e) => e.offsetParent !== null).length);
  const before = await page.textContent("[data-n]");
  const easy = await page.$('input[name="difficulty"][value="easy"]');
  if (easy && !isBounties) {
    await page.click('label:has(input[name="difficulty"][value="easy"])');
    await page.waitForTimeout(450);
    const wrong = await page.$$eval(".issue", (rows) => rows.filter((r) => r.offsetParent !== null && r.dataset.difficulty !== "easy").length);
    if (wrong) fail(where, `${wrong} non easy bugs visible after picking Easy`);
    const settled = await page.waitForFunction(() => {
      const shown = [...document.querySelectorAll(".issue")].filter((r) => r.offsetParent !== null).length;
      return String(shown) === document.querySelector("[data-n]").textContent.trim();
    }, null, { timeout: 3000 }).then(() => true, () => false);
    if (!settled) fail(where, `the count does not match the visible bugs (${await page.textContent("[data-n]")} vs ${await visible(".issue")})`);
    if (!/difficulty=easy/.test(page.url())) fail(where, "the URL does not keep the filter");
    await page.click('label:has(input[name="difficulty"][value="all"])');
    await page.waitForTimeout(450);
    if ((await page.textContent("[data-n]")).trim() !== before.trim()) fail(where, "picking All does not bring every bug back");
  }
  if (isBounties && (await page.$('select[name="amount"]'))) {
    const shownCards = () => page.$$eval(".bounty", (els) => els.filter((e) => e.offsetParent !== null).map((e) => parseFloat(e.dataset.amount)));
    await page.selectOption('select[name="amount"]', "100");
    await page.waitForTimeout(450);
    const amounts = await shownCards();
    if (amounts.some((a) => a < 100)) fail(where, "bounties under $100 still show after picking $100 or more");
    const settled = await page.waitForFunction(() => {
      const shown = [...document.querySelectorAll(".bounty")].filter((e) => e.offsetParent !== null).length;
      return String(shown) === document.querySelector("[data-n]").textContent.trim().replace(/,/g, "");
    }, null, { timeout: 3000 }).then(() => true, () => false);
    if (!settled) fail(where, "the count does not match the visible bounties");
    if (!/amount=100/.test(page.url())) fail(where, "the URL does not keep the amount");
    await page.selectOption('select[name="amount"]', "0");
    await page.selectOption('select[name="sort"]', "amount");
    await page.waitForTimeout(300);
    const sorted = await shownCards();
    if (sorted.some((a, i) => i && a > sorted[i - 1])) fail(where, "sorting by amount does not put the biggest first");
    await page.selectOption('select[name="sort"]', "best");
    if (easy) {
      await page.click('label:has(input[name="difficulty"][value="easy"])');
      await page.waitForTimeout(450);
      const wrong = await page.$$eval(".bounty", (els) => els.filter((e) => e.offsetParent !== null && e.dataset.difficulty !== "easy").length);
      if (wrong) fail(where, `${wrong} bounties that are not easy show after picking Easy`);
      await page.click('label:has(input[name="difficulty"][value="all"])');
      await page.waitForTimeout(300);
    }
    const back = await page.waitForFunction((n) => document.querySelector("[data-n]").textContent.trim() === n, before.trim(), { timeout: 3000 })
      .then(() => true, () => false);
    if (!back) fail(where, "clearing the bounty filters does not bring every bounty back");
  }
  const word = await page.evaluate(() => {
    const t = document.querySelector(".card h2, .card h3");
    return t ? t.textContent.split("/").pop().trim().split(/\s+/)[0].toLowerCase() : "";
  });
  if (word) {
    await page.fill('input[name="q"]', word);
    await page.waitForTimeout(500);
    const cards = await visible(".card");
    if (!cards) fail(where, `searching for "${word}" hides every card`);
    const reset = await page.$(".reset:not([hidden])");
    if (!reset) fail(where, "no Clear filters button after a search");
    else await reset.click();
    await page.waitForTimeout(300);
  }
  await page.fill('input[name="q"]', "zzzz-no-such-thing-qq");
  await page.waitForTimeout(450);
  if (!(await page.isVisible("[data-empty]"))) fail(where, "no empty state when nothing matches");
  await page.click("[data-empty] button");
  await page.waitForTimeout(300);
}

const engines = { chromium, firefox, webkit };
for (const [name, engine] of Object.entries(engines)) {
  const browser = await engine.launch();
  for (const sub of pages) {
    const where = `${name} /${sub}`;
    console.log(`${where}`);
    const isBounties = sub.startsWith("bounties");
    // desktop, light theme
    let { context, page, errors } = await open(browser, { viewport: { width: 1280, height: 900 }, colorScheme: "light" }, sub, where);
    if (!(await page.$("h1"))) fail(where, "no h1");
    await filters(page, where, isBounties);
    const theme = await page.$("[data-theme-toggle]");
    const bg = () => page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    const light = await bg();
    await theme.click(); // auto -> light
    await theme.click(); // light -> dark
    await page.waitForTimeout(450);
    if ((await page.getAttribute("html", "data-theme")) !== "dark" || (await bg()) === light) fail(where, "the theme button does not switch to dark");
    if (shots && name !== "firefox") await shot(page, path.join(shots, `${name}-${sub.replace("/", "") || "minecraft"}-dark.png`));
    await theme.click(); // dark -> auto
    if (shots) {
      await page.evaluate(() => window.scrollTo(0, 0));
      await page.waitForTimeout(300);
      await shot(page, path.join(shots, `${name}-${sub.replace("/", "") || "minecraft"}-light.png`));
    }
    if (isBounties) {
      const more = await page.$("[data-load-hidden]");
      if (more) {
        // cards far down the page are laid out as they come into view, so scroll first and let them settle
        await more.scrollIntoViewIfNeeded();
        await page.waitForTimeout(500);
        await more.click();
        await page.waitForSelector("#hidden-results .card, #hidden-results .note", { timeout: 8000 }).catch(() => fail(where, "hidden bounties never load"));
        if (shots && name === "chromium") await shot(page, path.join(shots, `${name}-bounties-hidden.png`));
      }
    }
    for (const e of errors) fail(where, `console: ${e}`);
    await context.close();

    // accessibility in both themes, reduced motion (axe needs to run its own script, so CSP is bypassed here)
    for (const scheme of ["light", "dark"]) {
      ({ context, page } = await open(browser, { viewport: { width: 1280, height: 900 }, colorScheme: scheme, reducedMotion: "reduce", bypassCSP: true }, sub, where));
      const moving = await page.evaluate(() => {
        const c = document.querySelector(".card.intro");
        return c ? parseFloat(getComputedStyle(c).animationDuration) : 0;
      });
      if (moving > 0.01) fail(where, `cards still animate with reduced motion (${moving}s)`);
      if (isBounties && await page.$("[data-load-hidden]")) {
        await (await page.$("[data-load-hidden]")).scrollIntoViewIfNeeded();
        await page.waitForTimeout(500);
        await page.click("[data-load-hidden]");
        await page.waitForTimeout(800);
      }
      await axe(page, where, scheme);
      await context.close();
    }
  }
  // phone screens
  const phone = name === "webkit" ? devices["iPhone 14"] : name === "chromium" ? devices["Pixel 7"] : null;
  if (phone) {
    for (const sub of pages) {
      const where = `${name} phone /${sub}`;
      console.log(where);
      const { context, page, errors } = await open(browser, { ...phone, colorScheme: sub === "popular/" ? "dark" : "light" }, sub, where);
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (wide > 1) fail(where, `the page is ${wide}px wider than the screen`);
      await filters(page, where, sub.startsWith("bounties"));
      if (shots) {
        await page.evaluate(() => window.scrollTo(0, 0));
        await page.waitForTimeout(300);
        await shot(page, path.join(shots, `${name}-phone-${sub.replace("/", "") || "minecraft"}.png`));
        await page.evaluate(() => window.scrollTo(0, 900));
        await page.waitForTimeout(400);
        await shot(page, path.join(shots, `${name}-phone-${sub.replace("/", "") || "minecraft"}-cards.png`));
      }
      for (const e of errors) fail(where, `console: ${e}`);
      await context.close();
    }
  }
  await browser.close();
}

server.close();
console.log(problems.length ? `\n${problems.length} problem(s)` : "\nEvery page passed in every browser.");
process.exit(problems.length ? 1 : 0);
