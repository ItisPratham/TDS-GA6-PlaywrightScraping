import asyncio
from playwright.async_api import async_playwright

SEEDS = [14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
BASE = "https://sanand0.github.io/tdsdata/js_table/?seed={}"

async def get_page_sum(page, url):
    await page.goto(url)
    await page.wait_for_selector("table")  # wait for JS to render the table
    text = await page.inner_text("body")
    total = 0
    for row in await page.query_selector_all("table td"):
        cell_text = (await row.inner_text()).strip()
        try:
            total += float(cell_text)
        except ValueError:
            pass  # skip non-numeric cells (e.g. text columns)
    return total

async def main():
    grand_total = 0
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        for seed in SEEDS:
            url = BASE.format(seed)
            s = await get_page_sum(page, url)
            print(f"Seed {seed}: sum = {s}")
            grand_total += s
        await browser.close()
    print(f"TOTAL SUM: {grand_total}")

asyncio.run(main())
